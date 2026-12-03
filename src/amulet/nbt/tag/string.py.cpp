#include <bit>
#include <fstream>
#include <string>

#include <pybind11/operators.h>
#include <pybind11/pybind11.h>
#include <pybind11/stl.h>
#include <pybind11/typing.h>

#include <amulet/zlib/zlib.hpp>

#include <amulet/io/binary_writer.hpp>
#include <amulet/nbt/nbt_encoding/binary.hpp>
#include <amulet/nbt/nbt_encoding/string.hpp>
#include <amulet/nbt/string_encoding/encoding.py.hpp>
#include <amulet/nbt/tag/abc.hpp>
#include <amulet/nbt/tag/copy.hpp>
#include <amulet/nbt/tag/serialisation.py.hpp>
#include <amulet/nbt/tag/string.hpp>
#include <amulet/nbt/tag/string.py.hpp>

namespace py = pybind11;

void init_string(py::module& m)
{
    py::classh<Amulet::NBT::StringTag, Amulet::NBT::AbstractBaseImmutableTag> StringTag(m, "StringTag",
        "A class that behaves like a string.");
    StringTag.def_property_readonly_static("tag_id", [](py::object) { return 8; });
    StringTag.def(
        py::init([](std::variant<Amulet::NBT::StringTag, Amulet::NBT::String> value) {
            return std::visit(
                [](auto&& arg) -> Amulet::NBT::StringTag {
                    using T = std::decay_t<decltype(arg)>;
                    return arg;
                },
                value);
        }),
        py::arg("value") = "");
    StringTag.def_property_readonly(
        "py_str",
        [](const Amulet::NBT::StringTag& self) -> Amulet::NBT::String {
            return self;
        },
        py::doc(
            "The data stored in the class as a python string.\n"
            "\n"
            "Any invalid bytes will be escaped to the range U+DC80 to U+DCFF."));
    StringTag.def_property_readonly(
        "py_bytes",
        [](const Amulet::NBT::StringTag& self) {
            return py::bytes(self);
        },
        py::doc(
            "The bytes stored in the class."));
    StringTag.def_property_readonly(
        "py_data",
        [](const Amulet::NBT::StringTag& self) -> py::object {
            return py::bytes(self);
        },
        py::doc(
            "A python representation of the class. Note that the return type is undefined and may change in the future.\n"
            "\n"
            "You would be better off using the py_{type} or np_array properties if you require a fixed type.\n"
            "This is here for convenience to get a python representation under the same property name.\n"));
    SerialiseTag(StringTag);
    StringTag.def(
        "__repr__",
        [](const Amulet::NBT::StringTag& self) {
            return "amulet.nbt.StringTag(" + py::repr(py::cast(Amulet::NBT::String(self))).cast<std::string>() + ")";
        });
    StringTag.def(
        "__str__",
        [](const Amulet::NBT::StringTag& self) -> Amulet::NBT::String {
            return self;
        });
    StringTag.def(
        "__bytes__",
        [](const Amulet::NBT::StringTag& self) {
            return py::bytes(self);
        });
    StringTag.def(
        py::pickle(
            [](const Amulet::NBT::StringTag& self) {
                return py::bytes(self);
            },
            [](py::bytes state) {
                return Amulet::NBT::StringTag(state);
            }));
    StringTag.def(
        "__copy__",
        [](const Amulet::NBT::StringTag& self) {
            return shallow_copy(self);
        });
    StringTag.def(
        "__deepcopy__",
        [](const Amulet::NBT::StringTag& self, py::typing::Optional<py::typing::Dict<py::int_, py::object>>) {
            return deep_copy(self);
        },
        py::arg("memo") = py::none());
    StringTag.def(
        "__hash__",
        [](const Amulet::NBT::StringTag& self) {
            return py::hash(py::make_tuple(8, py::bytes(self)));
        });
    StringTag.def(
        "__bool__",
        [](const Amulet::NBT::StringTag& self) {
            return !self.empty();
        });
    StringTag.def(
        "__eq__",
        [](const Amulet::NBT::StringTag& self, const Amulet::NBT::StringTag& other) {
            return self == other;
        },
        py::is_operator());
    StringTag.def(
        "__ge__",
        [](const Amulet::NBT::StringTag& self, const Amulet::NBT::StringTag& other) {
            return self >= other;
        },
        py::is_operator());
    StringTag.def(
        "__gt__",
        [](const Amulet::NBT::StringTag& self, const Amulet::NBT::StringTag& other) {
            return self > other;
        },
        py::is_operator());
    StringTag.def(
        "__le__",
        [](const Amulet::NBT::StringTag& self, const Amulet::NBT::StringTag& other) {
            return self <= other;
        },
        py::is_operator());
    StringTag.def(
        "__lt__",
        [](const Amulet::NBT::StringTag& self, const Amulet::NBT::StringTag& other) {
            return self < other;
        },
        py::is_operator());
}
