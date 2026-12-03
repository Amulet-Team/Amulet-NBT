#include <pybind11/pybind11.h>
#include <pybind11/stl.h>

#include <amulet/nbt/tag/compound.hpp>

namespace pybind11 {
namespace detail {

    template <>
    struct type_caster<Amulet::NBT::TagNode> : public variant_caster<Amulet::NBT::TagNode> {
        static constexpr auto name = const_name("amulet.nbt.AnyNBT");
    };

} // namespace detail
} // namespace pybind11
