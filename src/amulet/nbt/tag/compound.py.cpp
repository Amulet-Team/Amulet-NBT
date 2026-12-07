#include <pybind11/operators.h>
#include <pybind11/pybind11.h>
#include <pybind11/stl.h>
#include <pybind11/typing.h>

#include <amulet/pybind11_extensions/iterable.hpp>
#include <amulet/pybind11_extensions/mapping.hpp>

#include <bit>
#include <fstream>
#include <memory>
#include <string>
#include <unordered_map>
#include <utility>
#include <variant>
#include <vector>

#include <amulet/zlib/zlib.hpp>

#include <amulet/nbt/common.hpp>
#include <amulet/nbt/nbt_encoding/binary.hpp>
#include <amulet/nbt/nbt_encoding/string.hpp>
#include <amulet/nbt/string_encoding/encoding.py.hpp>
#include <amulet/nbt/tag/abc.hpp>
#include <amulet/nbt/tag/compound.hpp>
#include <amulet/nbt/tag/compound.py.hpp>
#include <amulet/nbt/tag/copy.hpp>
#include <amulet/nbt/tag/eq.hpp>
#include <amulet/nbt/tag/serialisation.py.hpp>
#include <amulet/nbt/tag/string.hpp>
#include <amulet/nbt/tag/string.py.hpp>

namespace py = pybind11;

namespace Amulet {
namespace NBT {
    class CompoundTagIterator {
    private:
        CompoundTagPtr tag;
        const CompoundTag::iterator begin;
        const CompoundTag::iterator end;
        CompoundTag::iterator pos;
        size_t size;

    public:
        CompoundTagIterator(
            CompoundTagPtr tag)
            : tag(tag)
            , begin(tag->begin())
            , end(tag->end())
            , pos(tag->begin())
            , size(tag->size()) { };
        Amulet::NBT::String next()
        {
            if (!is_valid()) {
                throw std::runtime_error("CompoundTag changed size during iteration.");
            }
            return (pos++)->first;
        };
        bool has_next()
        {
            return pos != end;
        };
        bool is_valid()
        {
            // This is not fool proof.
            // There are cases where this is true but the iterator is invalid.
            // The programmer should write good code and this will catch some of the bad cases.
            return size == tag->size() && begin == tag->begin() && end == tag->end();
        };
    };
} // namespace NBT
} // namespace Amulet

void CompoundTag_update(Amulet::NBT::CompoundTag& self, py::dict other)
{
    auto map = other.cast<Amulet::NBT::CompoundTagNative>();
    for (const auto& it : map) {
        self[it.first] = it.second;
    }
}

py::typing::Dict<std::variant<py::str, py::bytes>, Amulet::NBT::TagNode> CompoundTag_as_py_dict(const Amulet::NBT::CompoundTag& self)
{
    py::dict out;
    for (const auto& it : self) {
        py::object value = py::cast(it.second);
        try {
            py::str key = py::str(it.first);
            out[key] = value;
        } catch (py::error_already_set&) {
            py::bytes key = py::bytes(it.first);
            out[key] = value;
        }
    }
    return out;
}

template <
    typename T,
    std::enable_if_t<!is_shared_ptr<T>::value, bool> = true>
T new_tag()
{
    return T();
}

template <
    typename T,
    std::enable_if_t<is_shared_ptr<T>::value, bool> = true>
T new_tag()
{
    return std::make_shared<typename T::element_type>();
}

bool is_instance(py::handle obj, py::handle cls)
{
    int r = PyObject_IsInstance(obj.ptr(), cls.ptr());
    if (r == -1)
        throw py::error_already_set();
    return r == 1;
}

void init_compound(py::module& m, py::classh<Amulet::NBT::CompoundTag> CompoundTag)
{
    py::options options;
    py::classh<Amulet::NBT::CompoundTagIterator> CompoundTagIterator(py::handle(), "CompoundTagIterator", py::module_local());
    CompoundTagIterator.def(
        "__next__",
        [](Amulet::NBT::CompoundTagIterator& self) -> Amulet::NBT::String {
            if (self.has_next()) {
                return self.next();
            }
            throw py::stop_iteration("");
        });
    CompoundTagIterator.def(
        "__iter__",
        [](Amulet::NBT::CompoundTagIterator& self) {
            return self;
        });

    py::object AbstractBaseTag = m.attr("AbstractBaseTag");

    CompoundTag.def_property_readonly_static("tag_id", [](py::object) { return 10; });
    CompoundTag.def(
        py::init(
            [](
                Amulet::pybind11_extensions::PyObjectCpp<
                    std::variant<
                        Amulet::pybind11_extensions::PyObjectStr<"SupportsKeysAndGetItem[str | bytes, amulet.nbt.AnyNBT | amulet.nbt.AbstractBaseTag]">,
                        Amulet::pybind11_extensions::PyObjectStr<"SupportsKeysAndGetItem[str, amulet.nbt.AnyNBT | amulet.nbt.AbstractBaseTag]">,
                        Amulet::pybind11_extensions::PyObjectStr<"SupportsKeysAndGetItem[bytes, amulet.nbt.AnyNBT | amulet.nbt.AbstractBaseTag]">,
                        Amulet::pybind11_extensions::collections::Iterable<std::pair<std::variant<py::str, py::bytes>, Amulet::NBT::TagNode>>>>
                    value,
                const py::KWArgs<Amulet::NBT::TagNode>& kwargs) {
                Amulet::NBT::CompoundTagPtr tag = std::make_shared<Amulet::NBT::CompoundTag>();
                CompoundTag_update(*tag, py::dict(value));
                CompoundTag_update(*tag, kwargs);
                return tag;
            }),
        py::arg("value") = py::tuple());
    CompoundTag.def_property_readonly(
        "py_dict",
        &CompoundTag_as_py_dict,
        py::doc("A shallow copy of the CompoundTag as a python dictionary."));
    CompoundTag.def_property_readonly(
        "py_data",
        [](const Amulet::NBT::CompoundTag& self) -> py::object {
            return CompoundTag_as_py_dict(self);
        },
        py::doc(
            "A python representation of the class. Note that the return type is undefined and may change in the future.\n"
            "\n"
            "You would be better off using the py_{type} or np_array properties if you require a fixed type.\n"
            "This is here for convenience to get a python representation under the same property name.\n"));
    SerialiseTag(CompoundTag);
    CompoundTag.def(
        "__repr__",
        [](const Amulet::NBT::CompoundTag& self) {
            std::string out = "amulet.nbt.CompoundTag({";
            for (auto it = self.begin(); it != self.end(); it++) {
                if (it != self.begin()) {
                    out += ", ";
                }
                try {
                    out += py::repr(py::str(it->first));
                } catch (py::error_already_set&) {
                    out += py::repr(py::bytes(it->first));
                }
                out += ": ";
                out += py::repr(py::cast(it->second));
            }
            out += "})";
            return out;
        });
    CompoundTag.def(
        py::pickle(
            [](const Amulet::NBT::CompoundTag& self) {
                return py::bytes(Amulet::NBT::encode_nbt("", self, std::endian::big, Amulet::NBT::utf8_to_mutf8));
            },
            [](py::bytes state) {
                return std::get<Amulet::NBT::CompoundTagPtr>(
                    Amulet::NBT::decode_nbt(state, std::endian::big, Amulet::NBT::mutf8_to_utf8).tag_node);
            }));
    CompoundTag.def(
        "__copy__",
        [](const Amulet::NBT::CompoundTag& self) {
            return shallow_copy(self);
        });
    CompoundTag.def(
        "__deepcopy__",
        [](const Amulet::NBT::CompoundTag& self, py::typing::Optional<py::typing::Dict<py::int_, py::object>>) {
            return deep_copy(self);
        },
        py::arg("memo") = py::none());
    CompoundTag.def(
        "__str__",
        [](const Amulet::NBT::CompoundTag& self) {
            return py::str(py::dict(py::cast(self)));
        });
    CompoundTag.def(
        "__eq__",
        [](const Amulet::NBT::CompoundTag& self, const Amulet::NBT::CompoundTag& other) {
            return Amulet::NBT::NBTTag_eq(self, other);
        },
        py::is_operator());
    CompoundTag.def(
        "__len__",
        [](const Amulet::NBT::CompoundTag& self) {
            return self.size();
        });
    CompoundTag.def(
        "__bool__",
        [](const Amulet::NBT::CompoundTag& self) {
            return !self.empty();
        });
    CompoundTag.def(
        "__iter__",
        [](const Amulet::NBT::CompoundTagPtr self) -> py::typing::Iterator<Amulet::NBT::String> {
            return py::cast(Amulet::NBT::CompoundTagIterator(self));
        });
    CompoundTag.def(
        "__getitem__",
        [](const Amulet::NBT::CompoundTag& self, Amulet::pybind11_extensions::PyObjectCpp<Amulet::NBT::String> key) {
            auto it = self.find(py::cast<Amulet::NBT::String>(key));
            if (it == self.end()) {
                PyErr_SetObject(PyExc_KeyError, key.ptr());
                throw py::error_already_set();
            }
            return it->second;
        },
        py::arg("key"));
    options.disable_function_signatures();
    CompoundTag.def(
        "get",
        [](
            const Amulet::NBT::CompoundTag& self,
            Amulet::NBT::String key,
            py::object default_,
            py::typing::Type<Amulet::NBT::AbstractBaseTag> cls) -> py::object {
            auto it = self.find(key);
            if (it == self.end()) {
                return default_;
            }
            py::object tag = py::cast(it->second);
            if (is_instance(tag, cls)) {
                return tag;
            } else {
                return default_;
            }
        },
        py::arg("key"), py::arg("default") = py::none(), py::arg_v("cls", AbstractBaseTag, "amulet.nbt.AbstractBaseTag"),
        py::doc(
            "get[DefaultT = None, TagT = AnyNBT](self: amulet.nbt.CompoundTag, key: str | bytes, default: DefaultT = None, cls: type[TagT] = AnyNBT) -> TagT | DefaultT\n"
            "\n"
            "Get an item from the CompoundTag.\n"
            "\n"
            ":param key: The key to get\n"
            ":param default: The value to return if the key does not exist or the type is wrong.\n"
            ":param cls: The class that the stored tag must inherit from. If the type is incorrect default is returned.\n"
            ":return: The tag stored in the CompoundTag if the type is correct else default.\n"
            ":raises: KeyError if the key does not exist.\n"
            ":raises: TypeError if the stored type is not a subclass of cls."));
    options.enable_function_signatures();
    CompoundTag.def(
        "__contains__",
        [](const Amulet::NBT::CompoundTag& self, Amulet::NBT::String key) {
            auto it = self.find(key);
            return it != self.end();
        },
        py::arg("key"));
    py::object KeysView = py::module::import("collections.abc").attr("KeysView");
    CompoundTag.def(
        "keys",
        [KeysView](Amulet::pybind11_extensions::PyObjectCpp<Amulet::NBT::CompoundTag> self)->Amulet::pybind11_extensions::PyObjectStr<"collections.abc.KeysView[str]"> {
            return KeysView(std::move(self));
        });
    py::object ItemsView = py::module::import("collections.abc").attr("ItemsView");
    CompoundTag.def(
        "items",
        [ItemsView](Amulet::pybind11_extensions::PyObjectCpp<Amulet::NBT::CompoundTag> self)->Amulet::pybind11_extensions::PyObjectStr<"collections.abc.ItemsView[str, AnyNBT]"> {
            return ItemsView(std::move(self));
        });
    py::object ValuesView = py::module::import("collections.abc").attr("ValuesView");
    CompoundTag.def(
        "values",
        [ValuesView](Amulet::pybind11_extensions::PyObjectCpp<Amulet::NBT::CompoundTag> self)->Amulet::pybind11_extensions::PyObjectStr<"collections.abc.ValuesView[AnyNBT]"> {
            return ValuesView(std::move(self));
        });
    CompoundTag.def(
        "__setitem__",
        [](Amulet::NBT::CompoundTag& self, Amulet::NBT::String key, Amulet::NBT::TagNode value) {
            self[key] = value;
        },
        py::arg("key"), py::arg("value"));
    CompoundTag.def(
        "__delitem__",
        [](Amulet::NBT::CompoundTag& self, Amulet::pybind11_extensions::PyObjectCpp<Amulet::NBT::String> key) {
            auto it = self.find(py::cast<Amulet::NBT::String>(key));
            if (it == self.end()) {
                PyErr_SetObject(PyExc_KeyError, key.ptr());
                throw py::error_already_set();
            }
            self.erase(it);
        },
        py::arg("key"));
    py::object marker = py::module::import("builtins").attr("object")();
    CompoundTag.def(
        "pop",
        [marker](Amulet::NBT::CompoundTag& self, Amulet::pybind11_extensions::PyObjectCpp<Amulet::NBT::String> key, py::object default_) -> py::object {
            auto it = self.find(py::cast<Amulet::NBT::String>(key));
            if (it == self.end()) {
                if (default_.is(marker)) {
                    PyErr_SetObject(PyExc_KeyError, key.ptr());
                    throw py::error_already_set();
                } else {
                    return default_;
                }
            }
            Amulet::NBT::TagNode tag = it->second;
            self.erase(it);
            return py::cast(tag);
        },
        py::arg("key"), py::arg_v("default", marker, "..."));
    CompoundTag.def(
        "popitem",
        [](Amulet::NBT::CompoundTag& self) {
            auto it = self.begin();
            if (it == self.end()) {
                throw py::key_error("CompoundTag is empty.");
            }
            Amulet::NBT::CompoundTag::node_type node = self.extract(it);
            return std::make_pair(std::move(node.key()), std::move(node.mapped()));
        });
    CompoundTag.def(
        "clear",
        [](Amulet::NBT::CompoundTag& self) {
            self.clear();
        });
    CompoundTag.def(
        "update",
        [](Amulet::NBT::CompoundTag& self, py::object other, const py::kwargs& kwargs) {
            CompoundTag_update(self, py::dict(other));
            CompoundTag_update(self, kwargs);
        },
        py::arg("other") = py::tuple(), py::pos_only());
    CompoundTag.def(
        "setdefault",
        [](
            Amulet::NBT::CompoundTag& self,
            Amulet::NBT::String key,
            Amulet::NBT::TagNode default_tag,
            py::typing::Type<Amulet::NBT::AbstractBaseTag> cls) -> Amulet::NBT::TagNode {
            auto it = self.find(key);
            if (it != self.end()) {
                const auto& existing_tag = it->second;
                if (is_instance(py::cast(existing_tag, py::return_value_policy::reference), cls)) {
                    // if the key exists and has the right type
                    return existing_tag;
                }
            }
            self[std::move(key)] = default_tag;
            return default_tag;
        },
        py::arg("key"), py::arg("default"), py::arg_v("cls", AbstractBaseTag, "amulet.nbt.AbstractBaseTag"));
    CompoundTag.def_static(
        "fromkeys",
        [](Amulet::pybind11_extensions::collections::Iterable<Amulet::NBT::String> keys, Amulet::NBT::TagNode value) {
            Amulet::NBT::CompoundTagPtr tag_ptr = std::make_shared<Amulet::NBT::CompoundTag>();
            auto& tag = *tag_ptr;
            for (Amulet::NBT::String key : keys) {
                tag[std::move(key)] = value;
            }
            return tag;
        },
        py::arg("keys"), py::arg("value"));

#define COMPOUND_TAG_SETDEFAULT(ID, TAG_NAME, TAG, TAG_STORAGE, LIST_TAG)                                          \
    CompoundTag.def(                                                                                               \
        "setdefault_" TAG_NAME,                                                                                    \
        [](                                                                                                        \
            Amulet::NBT::CompoundTag& self,                                                                        \
            Amulet::NBT::String key,                                                                               \
            std::optional<TAG_STORAGE> default_) -> TAG_STORAGE {                                                  \
            auto it = self.find(key);                                                                              \
            if (it != self.end()) {                                                                                \
                if (auto* existing_tag = std::get_if<TAG_STORAGE>(&it->second)) {                                  \
                    return *existing_tag;                                                                          \
                }                                                                                                  \
            }                                                                                                      \
            /* if the key does not exist or exists but has the wrong type then set it */                           \
            TAG_STORAGE tag = default_ ? std::move(*default_) : new_tag<TAG_STORAGE>();                            \
            self[std::move(key)] = tag;                                                                            \
            return tag;                                                                                            \
        },                                                                                                         \
        py::arg("key"), py::arg("default") = py::none(),                                                           \
        py::doc(                                                                                                   \
            "Populate key if not defined or value is not " #TAG ". Return the value stored.\n"                     \
            "\n"                                                                                                   \
            "If default is a " #TAG " then it will be stored under key else a default instance will be created.\n" \
            "\n"                                                                                                   \
            ":param key: The key to populate and get\n"                                                            \
            ":param default: The default value to use. If None, the default " #TAG " is used.\n"                   \
            ":return: The " #TAG " stored in key"));

#define COMPOUND_TAG_GET(ID, TAG_NAME, TAG, TAG_STORAGE, LIST_TAG)                                                                                     \
    CompoundTag.def(                                                                                                                                   \
        "get_" TAG_NAME,                                                                                                                               \
        [](                                                                                                                                            \
            const Amulet::NBT::CompoundTag& self,                                                                                                      \
            Amulet::pybind11_extensions::PyObjectCpp<Amulet::NBT::String> key,                                                                         \
            std::optional<TAG_STORAGE> default_,                                                                                                       \
            bool raise_errors) -> std::optional<TAG_STORAGE> {                                                                                         \
            auto it = self.find(py::cast<Amulet::NBT::String>(key));                                                                                   \
            if (it == self.end()) {                                                                                                                    \
                if (raise_errors) {                                                                                                                    \
                    PyErr_SetObject(PyExc_KeyError, key.ptr());                                                                                        \
                    throw py::error_already_set();                                                                                                     \
                } else {                                                                                                                               \
                    return default_;                                                                                                                   \
                }                                                                                                                                      \
            }                                                                                                                                          \
            py::object tag = py::cast(it->second);                                                                                                     \
            if (py::isinstance<Amulet::NBT::TAG>(tag)) {                                                                                               \
                return tag.cast<TAG_STORAGE>();                                                                                                        \
            } else if (raise_errors) {                                                                                                                 \
                PyErr_SetObject(PyExc_TypeError, key.ptr());                                                                                           \
                throw py::error_already_set();                                                                                                         \
            } else {                                                                                                                                   \
                return default_;                                                                                                                       \
            }                                                                                                                                          \
        },                                                                                                                                             \
        py::arg("key"), py::arg("default") = py::none(), py::arg("raise_errors") = false,                                                              \
        py::doc(                                                                                                                                       \
            "get_" TAG_NAME "(*args, **kwargs)\n"                                                                                                      \
            "Overloaded function.\n"                                                                                                                   \
            "\n"                                                                                                                                       \
            "1. get_" TAG_NAME "(self: amulet.nbt.CompoundTag, key: str | bytes, default: " #TAG " | None, raise_errors: Literal[True]) -> " #TAG "\n" \
            "\n"                                                                                                                                       \
            "Get the tag stored in key if it is a " #TAG ".\n"                                                                                         \
            "\n"                                                                                                                                       \
            ":param key: The key to get\n"                                                                                                             \
            ":param default: The value to return if the key does not exist or holds the wrong type.\n"                                                 \
            ":param raise_errors: If True, KeyError and TypeError are raise on error.\n"                                                               \
            "    If False, default is returned on error.\n"                                                                                            \
            ":return: The " #TAG ".\n"                                                                                                                 \
            ":raises: KeyError if the key does not exist and raise_errors is True.\n"                                                                  \
            ":raises: TypeError if the stored type is not a " #TAG " and raise_errors is True.\n"                                                      \
            "\n"                                                                                                                                       \
            "2. get_" TAG_NAME "(self: amulet.nbt.CompoundTag, key: str | bytes, *, raise_errors: Literal[True]) -> " #TAG "\n"                        \
            "3. get_" TAG_NAME "(self: amulet.nbt.CompoundTag, key: str | bytes, default: " #TAG ", raise_errors: bool = ...) -> " #TAG "\n"           \
            "4. get_" TAG_NAME "(self: amulet.nbt.CompoundTag, key: str | bytes, default: " #TAG " | None = None, raise_errors: bool = False) -> " #TAG " | None"));

#define COMPOUND_TAG_POP(ID, TAG_NAME, TAG, TAG_STORAGE, LIST_TAG)                                                                                     \
    CompoundTag.def(                                                                                                                                   \
        "pop_" TAG_NAME,                                                                                                                               \
        [marker](                                                                                                                                      \
            Amulet::NBT::CompoundTag& self,                                                                                                            \
            Amulet::pybind11_extensions::PyObjectCpp<Amulet::NBT::String> key,                                                                         \
            std::optional<TAG_STORAGE> default_,                                                                                                       \
            bool raise_errors) -> std::optional<TAG_STORAGE> {                                                                                         \
            auto it = self.find(py::cast<Amulet::NBT::String>(key));                                                                                   \
            if (it == self.end()) {                                                                                                                    \
                if (raise_errors) {                                                                                                                    \
                    PyErr_SetObject(PyExc_KeyError, key.ptr());                                                                                        \
                    throw py::error_already_set();                                                                                                     \
                } else {                                                                                                                               \
                    return default_;                                                                                                                   \
                }                                                                                                                                      \
            }                                                                                                                                          \
            py::object existing_tag = py::cast(it->second);                                                                                            \
            if (py::isinstance<Amulet::NBT::TAG>(existing_tag)) {                                                                                      \
                self.erase(it);                                                                                                                        \
                return existing_tag.cast<TAG_STORAGE>();                                                                                               \
            } else if (raise_errors) {                                                                                                                 \
                PyErr_SetObject(PyExc_TypeError, key.ptr());                                                                                           \
                throw py::error_already_set();                                                                                                         \
            } else {                                                                                                                                   \
                return default_;                                                                                                                       \
            }                                                                                                                                          \
        },                                                                                                                                             \
        py::arg("key"), py::arg("default") = py::none(), py::arg("raise_errors") = false,                                                              \
        py::doc(                                                                                                                                       \
            "pop_" TAG_NAME "(*args, **kwargs)\n"                                                                                                      \
            "Overloaded function.\n"                                                                                                                   \
            "\n"                                                                                                                                       \
            "1. pop_" TAG_NAME "(self: amulet.nbt.CompoundTag, key: str | bytes, default: " #TAG " | None, raise_errors: Literal[True]) -> " #TAG "\n" \
            "\n"                                                                                                                                       \
            "Remove the specified key and return the corresponding value if it is a " #TAG ".\n"                                                       \
            "\n"                                                                                                                                       \
            "If the key exists but the type is incorrect, the value will not be removed.\n"                                                            \
            "\n"                                                                                                                                       \
            ":param key: The key to get and remove\n"                                                                                                  \
            ":param default: The value to return if the key does not exist or the type is wrong.\n"                                                    \
            ":param raise_errors: If True, KeyError and TypeError are raise on error. If False, default is returned on error.\n"                       \
            ":return: The " #TAG ".\n"                                                                                                                 \
            ":raises: KeyError if the key does not exist and raise_errors is True.\n"                                                                  \
            ":raises: TypeError if the stored type is not a " #TAG " and raise_errors is True.\n"                                                      \
            "\n"                                                                                                                                       \
            "2. pop_" TAG_NAME "(self: amulet.nbt.CompoundTag, key: str | bytes, *, raise_errors: Literal[True]) -> " #TAG "\n"                        \
            "3. pop_" TAG_NAME "(self: amulet.nbt.CompoundTag, key: str | bytes, default: " #TAG ", raise_errors: bool = ...) -> " #TAG "\n"           \
            "4. pop_" TAG_NAME "(self: amulet.nbt.CompoundTag, key: str | bytes, default: " #TAG " | None = None, raise_errors: bool = False) -> " #TAG " | None"));

    FOR_EACH_LIST_TAG(COMPOUND_TAG_SETDEFAULT)
    options.disable_function_signatures();
    FOR_EACH_LIST_TAG(COMPOUND_TAG_GET)
    FOR_EACH_LIST_TAG(COMPOUND_TAG_POP)
    options.enable_function_signatures();
#undef CASE
}
