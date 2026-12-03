#pragma once

#include <cstdint>
#include <string>
#include <utility>

#include <amulet/nbt/common.hpp>
#include <amulet/nbt/tag/abc.hpp>

namespace Amulet {
namespace NBT {
    // A string class that may contain utf-8 bytes and/or random bytes.
    class String : public std::string {
    public:
        using std::string::string;
        using std::string::operator=;

        String() = default;
        String(const std::string& value)
            : std::string(value)
        {
        }

        String(std::string&& value) noexcept
            : std::string(std::move(value))
        {
        }
    };

    class StringTag : public std::string, public AbstractBaseImmutableTag {
    public:
        using std::string::string;
        using std::string::operator=;

        StringTag() = default;
        StringTag(const std::string& value)
            : std::string(value) { };
        StringTag(std::string&& value) noexcept
            : std::string(std::move(value))
        {
        }
    };

    template <>
    struct tag_id<StringTag> {
        static constexpr std::uint8_t value = 8;
    };
} // namespace NBT
} // namespace Amulet

namespace std {
template <>
struct hash<Amulet::NBT::String> {
    std::size_t operator()(const Amulet::NBT::String& s) const noexcept
    {
        return std::hash<std::string> { }(s);
    }
};

template <>
struct hash<Amulet::NBT::StringTag> {
    std::size_t operator()(const Amulet::NBT::StringTag& s) const noexcept
    {
        return std::hash<std::string> { }(s);
    }
};
}
