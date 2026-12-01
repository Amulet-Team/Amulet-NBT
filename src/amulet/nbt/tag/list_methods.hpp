#pragma once

#include <concepts>
#include <cstddef>
#include <limits>
#include <stdexcept>
#include <string>
#include <variant>
#include <vector>

#include <amulet/nbt/tag/compound.hpp>
#include <amulet/nbt/tag/list.hpp>

namespace Amulet {
namespace NBT {
    inline size_t ListTag_size(const ListTag& self)
    {
        return std::visit([](auto&& list) -> size_t {
            using T = std::decay_t<decltype(list)>;
            if constexpr (std::is_same_v<T, std::monostate>) {
                return 0;
            } else {
                return list.size();
            }
        },
            self);
    }

    template <typename tagT>
        requires IsTagNodeElement<tagT>
    inline void ListTag_append(ListTag& self, tagT tag)
    {
        if (auto* list = std::get_if<std::vector<tagT>>(&self)) {
            list->push_back(std::move(tag));
        } else if (ListTag_size(self) == 0) {
            self.emplace<std::vector<tagT>>().push_back(std::move(tag));
        } else {
            throw type_error(
                "ListTag has element type " + std::to_string(self.index()) + " but the tag has type " + std::to_string(variant_index<ListTag, std::vector<tagT>>()));
        }
    }

    template <typename tagT>
        requires std::same_as<tagT, TagNode>
    inline void ListTag_append(ListTag& self, tagT node)
    {
        std::visit([&self](auto&& tag) {
            using T = std::decay_t<decltype(tag)>;
            ListTag_append<T>(self, std::move(tag));
        },
            std::move(node));
    }

    template <typename indexT, bool clamp = false>
    size_t ListTag_bounds_check(size_t size, indexT index)
    {
        size_t abs_index;
        if constexpr (std::is_signed_v<indexT>) {
            auto signed_index = static_cast<std::ptrdiff_t>(index);
            if (signed_index < 0) {
                auto signed_size = static_cast<std::ptrdiff_t>(size);
                if (signed_size < 0) {
                    throw std::runtime_error("ListTag size is too large.");
                }
                signed_index += signed_size;
                if constexpr (clamp) {
                    if (signed_index < 0) {
                        signed_index = 0;
                    }
                } else {
                    if (signed_index < 0) {
                        throw std::out_of_range("ListTag index is out of range.");
                    }
                }
            }
            abs_index = static_cast<size_t>(signed_index);
        } else {
            abs_index = static_cast<size_t>(index);
        }
        if constexpr (clamp) {
            if (size < abs_index) {
                abs_index = size;
            }
        } else {
            if (size <= abs_index) {
                throw std::out_of_range("ListTag index is out of range.");
            }
        }
        return abs_index;
    }

    template <typename tagT, typename indexT>
        requires IsTagNodeElement<tagT>
    tagT ListTag_get(const ListTag& self, indexT index)
    {
        auto& list_tag = std::get<std::vector<tagT>>(self);
        return list_tag[ListTag_bounds_check<indexT>(list_tag.size(), index)];
    }

    template <typename indexT>
    TagNode ListTag_get_node(const ListTag& self, indexT index)
    {
        return std::visit([&self, &index](auto&& list) -> TagNode {
            using T = std::decay_t<decltype(list)>;
            if constexpr (std::is_same_v<T, std::monostate>) {
                throw type_error("Cannot get from null ListTag.");
            } else {
                return list[ListTag_bounds_check<indexT>(list.size(), index)];
            }
        },
            self);
    }

    template <typename tagT, typename indexT>
        requires IsTagNodeElement<tagT>
    void ListTag_set(ListTag& self, indexT index, tagT tag)
    {
        // Get the unsigned index. Also do bounds checking.
        auto size = ListTag_size(self);
        size_t abs_index = ListTag_bounds_check<indexT>(size, index);
        if (auto* list_tag = std::get_if<std::vector<tagT>>(&self)) {
            // If the list type is the same as the tag
            (*list_tag)[abs_index] = std::move(tag);
        } else if (size == 1 && abs_index == 0) {
            // Overwriting the only value
            self.emplace<std::vector<tagT>>().push_back(std::move(tag));
        } else {
            throw type_error("NBT ListTag item mismatch.");
        }
    }

    template <typename indexT>
    void ListTag_del(ListTag& self, indexT index)
    {
        std::visit([&index](auto&& list) {
            using T = std::decay_t<decltype(list)>;
            if constexpr (std::is_same_v<T, std::monostate>) {
                // do nothing
            } else {
                size_t abs_index = ListTag_bounds_check<indexT>(list.size(), index);
                list.erase(list.begin() + abs_index);
            }
        },
            self);
    }

    template <typename indexT>
    inline TagNode ListTag_pop(ListTag& self, indexT index)
    {
        return std::visit([&index](auto&& list) -> TagNode {
            using T = std::decay_t<decltype(list)>;
            if constexpr (std::is_same_v<T, std::monostate>) {
                throw std::out_of_range("ListTag index is out of range.");
            } else {
                size_t abs_index = ListTag_bounds_check<indexT>(list.size(), index);
                typename T::value_type tag = std::move(list[abs_index]);
                list.erase(list.begin() + abs_index);
                return tag;
            }
        },
            self);
    }

    template <typename tagT, typename indexT>
        requires IsTagNodeElement<tagT>
    void ListTag_insert(ListTag& self, indexT index, tagT tag)
    {
        auto* list_tag = std::get_if<std::vector<tagT>>(&self);
        if (!list_tag) {
            if (ListTag_size(self) == 0) {
                list_tag = &self.emplace<std::vector<tagT>>();
            } else {
                throw type_error(
                    "ListTag has element type " + std::to_string(self.index()) + " but the tag has type " + std::to_string(variant_index<ListTag, std::vector<tagT>>()));
            }
        }
        size_t abs_index = ListTag_bounds_check<indexT, true>(list_tag->size(), index);
        list_tag->insert(list_tag->begin() + abs_index, std::move(tag));
    }

    template <typename tagT, typename indexT>
        requires std::same_as<tagT, TagNode>
    void ListTag_insert(ListTag& self, indexT index, tagT node)
    {
        std::visit([&self, &index](auto&& tag) {
            using T = std::decay_t<decltype(tag)>;
            ListTag_insert<T, indexT>(self, index, std::move(tag));
        },
            std::move(node));
    }

    template <typename tagT, typename indexT>
        requires IsTagNodeElement<tagT>
    size_t ListTag_index(const ListTag& self, const tagT& tag, indexT start = 0, indexT stop = std::numeric_limits<indexT>::max())
    {
        auto* list_tag_ptr = std::get_if<std::vector<tagT>>(&self);
        if (!list_tag_ptr) {
            throw std::invalid_argument("item is not in the ListTag");
        }
        auto& list_tag = *list_tag_ptr;
        size_t abs_start = ListTag_bounds_check<indexT, true>(list_tag.size(), start);
        size_t abs_stop = ListTag_bounds_check<indexT, true>(list_tag.size(), stop);
        for (size_t i = abs_start; i < abs_stop; i++) {
            const tagT& tag_i = list_tag[i];
            if (NBTTag_eq(tag, tag_i)) {
                return i;
            }
        }
        throw std::invalid_argument("item is not in the ListTag");
    }

    template <typename tagT>
        requires IsTagNodeElement<tagT>
    size_t ListTag_count(const ListTag& self, const tagT& tag)
    {
        auto* list_tag = std::get_if<std::vector<tagT>>(&self);
        if (!list_tag) {
            return 0;
        }
        size_t count = 0;
        for (const tagT& tag_i : *list_tag) {
            if (NBTTag_eq(tag, tag_i)) {
                count++;
            }
        }
        return count;
    }
} // namespace NBT
} // namespace Amulet
