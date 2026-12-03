#pragma once

#include <cstdint>
#include <string>

#include <amulet/nbt/tag/abc.hpp>
#include <amulet/nbt/tag/compound.hpp>
#include <amulet/nbt/tag/string.hpp>

namespace Amulet {
namespace NBT {
    class NamedTag {
    public:
        String name;
        TagNode tag_node;

        NamedTag(String name, TagNode tag_node)
            : name(std::move(name))
            , tag_node(std::move(tag_node))
        {
        }
    };
} // namespace NBT
} // namespace Amulet
