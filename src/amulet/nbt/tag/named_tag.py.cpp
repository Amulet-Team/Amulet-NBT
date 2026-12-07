#include <pybind11/operators.h>
#include <pybind11/pybind11.h>
#include <pybind11/stl.h>
#include <pybind11/typing.h>

#include <bit>
#include <fstream>
#include <ios>
#include <memory>
#include <stdexcept>
#include <string>
#include <variant>

#include <amulet/zlib/zlib.hpp>

#include <amulet/nbt/nbt_encoding/binary.hpp>
#include <amulet/nbt/nbt_encoding/string.hpp>
#include <amulet/nbt/string_encoding/encoding.py.hpp>
#include <amulet/nbt/tag/compound.hpp>
#include <amulet/nbt/tag/compound.py.hpp>
#include <amulet/nbt/tag/copy.hpp>
#include <amulet/nbt/tag/eq.hpp>
#include <amulet/nbt/tag/named_tag.hpp>
#include <amulet/nbt/tag/serialisation.py.hpp>

namespace py = pybind11;

namespace AmuletPy {
class NamedTagIterator {
private:
    py::object named_tag;
    size_t index;

public:
    NamedTagIterator(py::object named_tag)
        : named_tag(named_tag)
        , index(0)
    {
    }
    py::object next()
    {
        switch (index) {
        case 0:
            index++;
            return named_tag.attr("name");
        case 1:
            index++;
            return named_tag.attr("tag");
        default:
            throw pybind11::stop_iteration("");
        }
    }
};
}

void init_named_tag(py::module& m)
{
    py::object mutf8_encoding = m.attr("mutf8_encoding");
    py::object java_encoding = m.attr("java_encoding");

    py::classh<AmuletPy::NamedTagIterator> NamedTagIterator(py::handle(), "NamedTagIterator", py::module_local());
    NamedTagIterator.def(
        "__next__",
        &AmuletPy::NamedTagIterator::next);
    NamedTagIterator.def(
        "__iter__",
        [](Amulet::pybind11_extensions::PyObjectCpp<AmuletPy::NamedTagIterator> self) {
            return self;
        });

    py::classh<Amulet::NBT::NamedTag> NamedTag(m, "NamedTag");
    NamedTag.def(
        py::init([](std::optional<Amulet::NBT::TagNode> tag, Amulet::NBT::String name) {
            if (tag) {
                return Amulet::NBT::NamedTag(std::move(name), std::move(*tag));
            } else {
                return Amulet::NBT::NamedTag(std::move(name), std::make_shared<Amulet::NBT::CompoundTag>());
            }
        }),
        py::arg("tag") = py::none(), py::arg("name") = "");
    NamedTag.def_property(
        "name",
        [](const Amulet::NBT::NamedTag& self) {
            return self.name;
        },
        py::cpp_function(
            [](Amulet::NBT::NamedTag& self, Amulet::NBT::String name) {
                self.name = std::move(name);
            },
            py::is_setter(),
            py::is_method(NamedTag),
            py::arg("name")));
    NamedTag.def_property(
        "tag",
        [](const Amulet::NBT::NamedTag& self) {
            return self.tag_node;
        },
        py::cpp_function(
            [](Amulet::NBT::NamedTag& self, Amulet::NBT::TagNode tag) {
                self.tag_node = std::move(tag);
            },
            py::is_setter(),
            py::is_method(NamedTag),
            py::arg("tag")));
    NamedTag.def(
        "to_nbt",
        [](
            const Amulet::NBT::NamedTag& self,
            const Amulet::NBT::EncodingPreset& preset) {
            return to_nbt_bytes(
                self.tag_node,
                self.name,
                preset.compressed,
                preset.endianness,
                preset.string_encoding.encode);
        },
        py::kw_only(),
        py::arg("preset") = java_encoding,
        py::doc(
            "Get the data in binary NBT format.\n"
            "\n"
            ":param preset: A class containing endianness and encoding presets.\n"
            ":return: The binary NBT representation of the class."));
    NamedTag.def(
        "to_nbt",
        [](
            const Amulet::NBT::NamedTag& self,
            bool compressed,
            bool little_endian,
            const Amulet::NBT::StringEncoding& string_encoding) {
            return to_nbt_bytes(
                self.tag_node,
                self.name,
                compressed,
                little_endian ? std::endian::little : std::endian::big,
                string_encoding.encode);
        },
        py::kw_only(),
        py::arg("compressed") = true,
        py::arg("little_endian") = false,
        py::arg("string_encoding") = mutf8_encoding,
        py::doc(
            "Get the data in binary NBT format.\n"
            "\n"
            ":param compressed: Should the bytes be compressed with gzip.\n"
            ":param little_endian: Should the bytes be saved in little endian format. Ignored if preset is defined.\n"
            ":param string_encoding: The StringEncoding to use. Ignored if preset is defined.\n"
            ":return: The binary NBT representation of the class."));
    NamedTag.def(
        "save_to",
        [](
            const Amulet::NBT::NamedTag& self,
            FilePathOrWriteable filepath_or_writeable,
            const Amulet::NBT::EncodingPreset& preset) {
            return save_to(
                self.tag_node,
                std::move(filepath_or_writeable),
                self.name,
                preset.compressed,
                preset.endianness,
                preset.string_encoding.encode);
        },
        py::arg("filepath_or_writeable") = py::none(),
        py::pos_only(),
        py::kw_only(),
        py::arg("preset") = java_encoding,
        py::doc(
            "Convert the data to the binary NBT format. Optionally write to a file.\n"
            "\n"
            "If filepath_or_writeable is a valid file path in string form the data will be written to that file.\n"
            "\n"
            "If filepath_or_writeable is a file like object the bytes will be written to it using .write method.\n"
            "\n"
            ":param filepath_or_writeable: A path or writeable object to write the data to.\n"
            ":param preset: A class containing endianness and encoding presets.\n"
            ":return: The binary NBT representation of the class."));
    NamedTag.def(
        "save_to",
        [](
            const Amulet::NBT::NamedTag& self,
            FilePathOrWriteable filepath_or_writeable,
            bool compressed,
            bool little_endian,
            const Amulet::NBT::StringEncoding& string_encoding) {
            return save_to(
                self.tag_node,
                std::move(filepath_or_writeable),
                self.name,
                compressed,
                little_endian ? std::endian::little : std::endian::big,
                string_encoding.encode);
        },
        py::arg("filepath_or_writeable") = py::none(),
        py::pos_only(),
        py::kw_only(),
        py::arg("compressed") = true,
        py::arg("little_endian") = false,
        py::arg("string_encoding") = mutf8_encoding,
        py::doc(
            "Convert the data to the binary NBT format. Optionally write to a file.\n"
            "\n"
            "If filepath_or_writeable is a valid file path in string form the data will be written to that file.\n"
            "\n"
            "If filepath_or_writeable is a file like object the bytes will be written to it using .write method.\n"
            "\n"
            ":param filepath_or_writeable: A path or writeable object to write the data to.\n"
            ":param compressed: Should the bytes be compressed with gzip.\n"
            ":param little_endian: Should the bytes be saved in little endian format. Ignored if preset is defined.\n"
            ":param string_encoding: The StringEncoding to use. Ignored if preset is defined.\n"
            ":return: The binary NBT representation of the class."));
    NamedTag.def(
        "to_snbt",
        [](
            const Amulet::NBT::NamedTag& self,
            Indent indent) {
            return to_snbt(self.tag_node, std::move(indent));
        },
        py::arg("indent") = py::none(),
        py::doc(
            "Convert the data to the Stringified NBT format.\n"
            "\n"
            ":param indent:\n"
            "    If None (the default) the SNBT will be on one line.\n"
            "    If an int will be multi-line SNBT with this many spaces per indentation.\n"
            "    If a string will be multi-line SNBT with this string as the indentation.\n"
            ":return: The SNBT string."));
    NamedTag.def(
        "__repr__",
        [](const Amulet::NBT::NamedTag& self) {
            std::string out = "amulet.nbt.NamedTag(";
            out += py::repr(py::cast(self.tag_node));
            out += ", ";
            try {
                out += py::repr(py::str(self.name));
            } catch (py::error_already_set&) {
                out += py::repr(py::bytes(self.name));
            }
            out += ")";
            return out;
        });
    NamedTag.def(
        py::pickle(
            [](const Amulet::NBT::NamedTag& self) {
                return py::bytes(Amulet::NBT::encode_nbt(self, std::endian::big, Amulet::NBT::utf8_to_mutf8));
            },
            [](py::bytes state) {
                return Amulet::NBT::decode_nbt(state, std::endian::big, Amulet::NBT::mutf8_to_utf8);
            }));
    NamedTag.def(
        "__copy__",
        [](const Amulet::NBT::NamedTag& self) {
            return shallow_copy(self);
        });
    NamedTag.def(
        "__deepcopy__",
        [](const Amulet::NBT::NamedTag& self, py::typing::Optional<py::typing::Dict<py::int_, py::object>>) {
            return deep_copy(self);
        },
        py::arg("memo") = py::none());
    NamedTag.def(
        "__eq__",
        [](const Amulet::NBT::NamedTag& self, const Amulet::NBT::NamedTag& other) {
            return self.name == other.name && Amulet::NBT::NBTTag_eq(self.tag_node, other.tag_node);
        },
        py::is_operator());
    NamedTag.def(
        "__getitem__",
        [](const Amulet::NBT::NamedTag& self, Py_ssize_t item) -> Amulet::pybind11_extensions::PyObjectCpp<std::variant<Amulet::NBT::String, Amulet::NBT::TagNode>> {
            if (item < 0) {
                item += 2;
            }
            switch (item) {
            case 0:
                return py::cast(self.name);
            case 1:
                return py::cast(self.tag_node);
            default:
                throw std::out_of_range("Index out of range");
            }
        },
        py::arg("item"));
    NamedTag.def(
        "__iter__",
        [](Amulet::pybind11_extensions::PyObjectCpp<Amulet::NBT::NamedTag> self) -> py::typing::Iterator<std::variant<Amulet::NBT::String, Amulet::NBT::TagNode>> {
            return py::cast(AmuletPy::NamedTagIterator(self));
        });

#define CASE(ID, TAG_NAME, TAG, TAG_STORAGE, LIST_TAG)                 \
    NamedTag.def_property_readonly(                                    \
        TAG_NAME,                                                      \
        [](const Amulet::NBT::NamedTag& self) {                        \
            if (!std::holds_alternative<TAG_STORAGE>(self.tag_node)) { \
                throw pybind11::type_error("tag_node is not a " #TAG); \
            }                                                          \
            return std::get<TAG_STORAGE>(self.tag_node);               \
        },                                                             \
        py::doc(                                                       \
            "Get the tag if it is a " #TAG ".\n"                       \
            "\n"                                                       \
            ":return: The " #TAG ".\n"                                 \
            ":raises: TypeError if the stored type is not a " #TAG));

    FOR_EACH_LIST_TAG(CASE)
#undef CASE
}
