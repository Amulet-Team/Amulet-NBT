from __future__ import annotations

import collections.abc
import os
import types
import typing
from builtins import str as SNBTType

import numpy
import numpy.typing

from . import _amulet_nbt, _version

__all__: list[str] = [
    "AbstractBaseArrayTag",
    "AbstractBaseFloatTag",
    "AbstractBaseImmutableTag",
    "AbstractBaseIntTag",
    "AbstractBaseMutableTag",
    "AbstractBaseNumericTag",
    "AbstractBaseTag",
    "AnyNBT",
    "ArrayType",
    "ByteArrayTag",
    "ByteTag",
    "CompoundTag",
    "DoubleTag",
    "EncodingPreset",
    "FloatTag",
    "FloatType",
    "IntArrayTag",
    "IntTag",
    "IntType",
    "ListTag",
    "LongArrayTag",
    "LongTag",
    "NamedTag",
    "NumberType",
    "ReadOffset",
    "Readable",
    "SNBTType",
    "ShortTag",
    "StringEncoding",
    "StringTag",
    "SupportsKeysAndGetItem",
    "TAG_Byte",
    "TAG_Byte_Array",
    "TAG_Compound",
    "TAG_Double",
    "TAG_Float",
    "TAG_Int",
    "TAG_Int_Array",
    "TAG_List",
    "TAG_Long",
    "TAG_Long_Array",
    "TAG_Short",
    "TAG_String",
    "Writeable",
    "bedrock_encoding",
    "compiler_config",
    "java_encoding",
    "mutf8_encoding",
    "read_nbt",
    "read_nbt_array",
    "read_snbt",
    "utf8_encoding",
    "utf8_escape_encoding",
]

class StringEncoding:
    def __repr__(self) -> str: ...
    def decode(self, data: bytes) -> bytes: ...
    def encode(self, data: bytes) -> bytes: ...

class EncodingPreset:
    def __repr__(self) -> str: ...
    @property
    def compressed(self) -> bool: ...
    @property
    def little_endian(self) -> bool: ...
    @property
    def string_encoding(self) -> StringEncoding: ...

class Readable(typing.Protocol):
    def read(self) -> bytes: ...

class Writeable(typing.Protocol):
    def write(self, s: bytes) -> typing.Any: ...

class SupportsKeysAndGetItem[KT, VT](typing.Protocol):
    def __getitem__(self, key: KT) -> VT: ...
    def keys(self) -> collections.abc.Iterable[KT]: ...

class AbstractBaseTag:
    """
    Abstract Base Class for all tag classes
    """

    tag_id: typing.ClassVar[int] = -1
    def __copy__(self) -> typing.Self:
        """
        A shallow copy of the class

        >>> import copy
        >>> from amulet.nbt import ListTag
        >>> tag = ListTag()
        >>> tag2 = copy.copy(tag)
        """

    def __deepcopy__(self, memo: dict[int, typing.Any] | None = None) -> typing.Self:
        """
        A deep copy of the class

        >>> import copy
        >>> from amulet.nbt import ListTag
        >>> tag = ListTag()
        >>> tag2 = copy.deepcopy(tag)
        """

    @typing.overload
    def __eq__(self, other: typing.Self) -> bool:
        """
        Check if the instance is equal to another instance.

        This will only return True if the tag type is the same and the data contained is the same.

        >>> from amulet.nbt import ByteTag, ShortTag
        >>> tag1 = ByteTag(1)
        >>> tag2 = ByteTag(2)
        >>> tag3 = ShortTag(1)
        >>> tag1 == tag1  # True
        >>> tag1 == tag2  # False
        >>> tag1 == tag3  # False
        """

    @typing.overload
    def __eq__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    def __hash__(self) -> int:
        """
        A hash of the data in the class.
        """

    def __repr__(self) -> str:
        """
        A string representation of the object to show how it can be constructed.

        >>> from amulet.nbt import ByteTag
        >>> tag = ByteTag(1)
        >>> repr(tag)  # "ByteTag(1)"
        """

    def __str__(self) -> str:
        """
        A string representation of the object.
        """

    @typing.overload
    def save_to(
        self,
        filepath_or_writeable: None | os.PathLike | str | bytes | Writeable = None,
        /,
        *,
        preset: EncodingPreset = java_encoding,
        name: str | bytes | None = "",
    ) -> bytes:
        """
        Convert the data to the binary NBT format. Optionally write to a file.

        If filepath_or_writeable is a valid file path in string form the data will be written to that file.

        If filepath_or_writeable is a file like object the bytes will be written to it using .write method.

        :param filepath_or_writeable: A path or writeable object to write the data to.
        :param preset: A class containing endianness and encoding presets.
        :param name: The root tag name, or `None` for unnamed tag.
        :return: The binary NBT representation of the class.
        """

    @typing.overload
    def save_to(
        self,
        filepath_or_writeable: None | os.PathLike | str | bytes | Writeable = None,
        /,
        *,
        compressed: bool = True,
        little_endian: bool = False,
        string_encoding: StringEncoding = mutf8_encoding,
        name: str | bytes | None = "",
    ) -> bytes:
        """
        Convert the data to the binary NBT format. Optionally write to a file.

        If filepath_or_writeable is a valid file path in string form the data will be written to that file.

        If filepath_or_writeable is a file like object the bytes will be written to it using .write method.

        :param filepath_or_writeable: A path or writeable object to write the data to.
        :param compressed: Should the bytes be compressed with gzip.
        :param little_endian: Should the bytes be saved in little endian format. Ignored if preset is defined.
        :param string_encoding: The StringEncoding to use. Ignored if preset is defined.
        :param name: The root tag name, or `None` for unnamed tag.
        :return: The binary NBT representation of the class.
        """

    @typing.overload
    def to_nbt(
        self, *, preset: EncodingPreset = java_encoding, name: str | bytes | None = ""
    ) -> bytes:
        """
        Get the data in binary NBT format.

        :param preset: A class containing endianness and encoding presets.
        :param name: The root tag name, or `None` for unnamed tag.
        :return: The binary NBT representation of the class.
        """

    @typing.overload
    def to_nbt(
        self,
        *,
        compressed: bool = True,
        little_endian: bool = False,
        string_encoding: StringEncoding = mutf8_encoding,
        name: str | bytes | None = "",
    ) -> bytes:
        """
        Get the data in binary NBT format.

        :param compressed: Should the bytes be compressed with gzip.
        :param little_endian: Should the bytes be saved in little endian format. Ignored if preset is defined.
        :param string_encoding: The StringEncoding to use. Ignored if preset is defined.
        :param name: The root tag name, or `None` for unnamed tag.
        :return: The binary NBT representation of the class.
        """

    def to_snbt(
        self, indent: None | typing.SupportsInt | typing.SupportsIndex | str = None
    ) -> str:
        """
        Convert the data to the Stringified NBT format.

        :param indent:
            If None (the default) the SNBT will be on one line.
            If an int will be multi-line SNBT with this many spaces per indentation.
            If a string will be multi-line SNBT with this string as the indentation.
        :return: The SNBT string.
        """

    @property
    def py_data(self) -> typing.Any:
        """
        A python representation of the class. Note that the return type is undefined and may change in the future.

        You would be better off using the py_{type} or np_array properties if you require a fixed type.
        This is here for convenience to get a python representation under the same property name.
        """

class AbstractBaseImmutableTag(AbstractBaseTag):
    """
    Abstract Base Class for all immutable tag classes
    """

class AbstractBaseNumericTag(AbstractBaseImmutableTag):
    """
    Abstract Base Class for all numeric tag classes
    """

    def __bool__(self) -> bool:
        """
        Get a python bool representation of the class.
        """

    def __float__(self) -> float:
        """
        Get a python float representation of the class.
        """

    @typing.overload
    def __ge__(self, other: typing.Self) -> bool:
        """
        Check if the tag is greater than or equal to another tag.
        """

    @typing.overload
    def __ge__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    @typing.overload
    def __gt__(self, other: typing.Self) -> bool:
        """
        Check if the tag is greater than another tag.
        """

    @typing.overload
    def __gt__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    def __int__(self) -> int:
        """
        Get a python int representation of the class.
        """

    @typing.overload
    def __le__(self, other: typing.Self) -> bool:
        """
        Check if the tag is less than or equal to another tag.
        """

    @typing.overload
    def __le__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    @typing.overload
    def __lt__(self, other: typing.Self) -> bool:
        """
        Check if the tag is less than another tag.
        """

    @typing.overload
    def __lt__(self, other: typing.Any) -> bool | types.NotImplementedType: ...

class AbstractBaseIntTag(AbstractBaseNumericTag):
    """
    Abstract Base Class for all int tag classes
    """

    @property
    def py_int(self) -> int:
        """
        A python int representation of the class.

        The returned data is immutable so changes will not mirror the instance.
        """

class AbstractBaseFloatTag(AbstractBaseNumericTag):
    """
    Abstract Base Class for all float tag classes.
    """

    @property
    def py_float(self) -> float:
        """
        A python float representation of the class.

        The returned data is immutable so changes will not mirror the instance.
        """

class AbstractBaseMutableTag(AbstractBaseTag):
    """
    Abstract Base Class for all mutable tag classes.
    """

    __hash__: typing.ClassVar[None] = None  # type: ignore

class AbstractBaseArrayTag(AbstractBaseMutableTag):
    """
    Abstract Base Class for all array tag classes.
    """

    def __contains__(self, item: typing.Any) -> bool:
        """
        Check if an item is in the array.

        >>> from amulet.nbt import ByteArrayTag
        >>> tag = ByteArrayTag([1, 2, 3])
        >>> 1 in tag  # True
        """

    @typing.overload
    def __getitem__(self, item: int) -> numpy.signedinteger:
        """
        Get item(s) from the array.

        This supports the full numpy protocol.
        If a numpy array is returned, the array data is the same as the data contained in this class.

        >>> from amulet.nbt import ByteArrayTag
        >>> import numpy
        >>> tag = ByteArrayTag([1, 2, 3])
        >>> tag[0]  # 1
        >>> tag[:1]  # numpy.array([1], dtype=numpy.int8)
        >>> tag[numpy.array([1, 2])]  # numpy.array([2, 3], dtype=int8)
        """

    @typing.overload
    def __getitem__(self, item: slice) -> numpy.typing.NDArray[numpy.signedinteger]: ...
    @typing.overload
    def __getitem__(
        self,
        item: (
            collections.abc.Iterable[typing.SupportsInt | typing.SupportsIndex]
            | collections.abc.Iterable[bool]
        ),
    ) -> numpy.typing.NDArray[numpy.signedinteger]: ...
    def __iter__(self) -> collections.abc.Iterator[int]:
        """
        Iterate through the items in the array.

        >>> from amulet.nbt import ByteArrayTag
        >>> tag = ByteArrayTag([1, 2, 3])
        >>> for num in tag:
        >>>     pass
        >>> iter(tag)
        """

    def __len__(self) -> int:
        """
        The length of the array.

        >>> from amulet.nbt import ByteArrayTag
        >>> tag = ByteArrayTag([1, 2, 3])
        >>> len(tag)  # 3
        """

    def __reversed__(self) -> collections.abc.Iterator[int]:
        """
        Iterate through the items in the array in reverse order.

        >>> from amulet.nbt import ByteArrayTag
        >>> tag = ByteArrayTag([1, 2, 3])
        >>> for num in reversed(tag):
        >>>     pass
        """

    @typing.overload
    def __setitem__(
        self, item: int, value: typing.SupportsInt | typing.SupportsIndex
    ) -> None:
        """
        Set item(s) in the array.

        This supports the full numpy protocol.

        >>> from amulet.nbt import ByteArrayTag
        >>> import numpy
        >>> tag = ByteArrayTag([1, 2, 3])
        >>> tag[0] = 10  # [10, 2, 3]
        >>> tag[:2] = [4, 5]  # [4, 5, 3]
        >>> tag[numpy.array([1, 2])] = [6, 7]  # [4, 6, 7]
        """

    @typing.overload
    def __setitem__(
        self,
        item: slice,
        value: collections.abc.Iterable[typing.SupportsInt | typing.SupportsIndex],
    ) -> None: ...
    @typing.overload
    def __setitem__(
        self,
        item: (
            collections.abc.Iterable[typing.SupportsInt | typing.SupportsIndex]
            | collections.abc.Iterable[bool]
        ),
        value: collections.abc.Iterable[typing.SupportsInt | typing.SupportsIndex],
    ) -> None: ...
    @property
    def np_array(self) -> numpy.ndarray:
        """
        A numpy array holding the same internal data.

        Changes to the array will also modify the internal state.
        """

class ByteTag(AbstractBaseIntTag):
    """
    A 1 byte integer class.

    Can Store numbers between -(2^7) and (2^7 - 1)
    """

    tag_id: typing.ClassVar[int] = 1
    def __bool__(self) -> bool: ...
    def __copy__(self) -> ByteTag: ...
    def __deepcopy__(self, memo: dict[int, typing.Any] | None = None) -> ByteTag: ...
    @typing.overload
    def __eq__(self, other: ByteTag) -> bool: ...
    @typing.overload
    def __eq__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    def __float__(self) -> float: ...
    @typing.overload
    def __ge__(self, other: ByteTag) -> bool: ...
    @typing.overload
    def __ge__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    @typing.overload
    def __gt__(self, other: ByteTag) -> bool: ...
    @typing.overload
    def __gt__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    def __hash__(self) -> int: ...
    def __init__(
        self, value: typing.SupportsInt | typing.SupportsIndex = 0
    ) -> None: ...
    def __int__(self) -> int: ...
    @typing.overload
    def __le__(self, other: ByteTag) -> bool: ...
    @typing.overload
    def __le__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    @typing.overload
    def __lt__(self, other: ByteTag) -> bool: ...
    @typing.overload
    def __lt__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    def __repr__(self) -> str: ...
    def __str__(self) -> str: ...
    @typing.overload
    def save_to(
        self,
        filepath_or_writeable: None | os.PathLike | str | bytes | Writeable = None,
        /,
        *,
        preset: EncodingPreset = java_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    @typing.overload
    def save_to(
        self,
        filepath_or_writeable: None | os.PathLike | str | bytes | Writeable = None,
        /,
        *,
        compressed: bool = True,
        little_endian: bool = False,
        string_encoding: StringEncoding = mutf8_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    @typing.overload
    def to_nbt(
        self, *, preset: EncodingPreset = java_encoding, name: str | bytes | None = ""
    ) -> bytes: ...
    @typing.overload
    def to_nbt(
        self,
        *,
        compressed: bool = True,
        little_endian: bool = False,
        string_encoding: StringEncoding = mutf8_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    def to_snbt(
        self, indent: None | typing.SupportsInt | typing.SupportsIndex | str = None
    ) -> str: ...
    @property
    def py_data(self) -> typing.Any:
        """
        A python representation of the class. Note that the return type is undefined and may change in the future.

        You would be better off using the py_{type} or np_array properties if you require a fixed type.
        This is here for convenience to get a python representation under the same property name.
        """

    @property
    def py_int(self) -> int:
        """
        A python int representation of the class.

        The returned data is immutable so changes will not mirror the instance.
        """

class ShortTag(AbstractBaseIntTag):
    """
    A 2 byte integer class.

    Can Store numbers between -(2^15) and (2^15 - 1)
    """

    tag_id: typing.ClassVar[int] = 2
    def __bool__(self) -> bool: ...
    def __copy__(self) -> ShortTag: ...
    def __deepcopy__(self, memo: dict[int, typing.Any] | None = None) -> ShortTag: ...
    @typing.overload
    def __eq__(self, other: ShortTag) -> bool: ...
    @typing.overload
    def __eq__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    def __float__(self) -> float: ...
    @typing.overload
    def __ge__(self, other: ShortTag) -> bool: ...
    @typing.overload
    def __ge__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    @typing.overload
    def __gt__(self, other: ShortTag) -> bool: ...
    @typing.overload
    def __gt__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    def __hash__(self) -> int: ...
    def __init__(
        self, value: typing.SupportsInt | typing.SupportsIndex = 0
    ) -> None: ...
    def __int__(self) -> int: ...
    @typing.overload
    def __le__(self, other: ShortTag) -> bool: ...
    @typing.overload
    def __le__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    @typing.overload
    def __lt__(self, other: ShortTag) -> bool: ...
    @typing.overload
    def __lt__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    def __repr__(self) -> str: ...
    def __str__(self) -> str: ...
    @typing.overload
    def save_to(
        self,
        filepath_or_writeable: None | os.PathLike | str | bytes | Writeable = None,
        /,
        *,
        preset: EncodingPreset = java_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    @typing.overload
    def save_to(
        self,
        filepath_or_writeable: None | os.PathLike | str | bytes | Writeable = None,
        /,
        *,
        compressed: bool = True,
        little_endian: bool = False,
        string_encoding: StringEncoding = mutf8_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    @typing.overload
    def to_nbt(
        self, *, preset: EncodingPreset = java_encoding, name: str | bytes | None = ""
    ) -> bytes: ...
    @typing.overload
    def to_nbt(
        self,
        *,
        compressed: bool = True,
        little_endian: bool = False,
        string_encoding: StringEncoding = mutf8_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    def to_snbt(
        self, indent: None | typing.SupportsInt | typing.SupportsIndex | str = None
    ) -> str: ...
    @property
    def py_data(self) -> typing.Any:
        """
        A python representation of the class. Note that the return type is undefined and may change in the future.

        You would be better off using the py_{type} or np_array properties if you require a fixed type.
        This is here for convenience to get a python representation under the same property name.
        """

    @property
    def py_int(self) -> int:
        """
        A python int representation of the class.

        The returned data is immutable so changes will not mirror the instance.
        """

class IntTag(AbstractBaseIntTag):
    """
    A 4 byte integer class.

    Can Store numbers between -(2^31) and (2^31 - 1)
    """

    tag_id: typing.ClassVar[int] = 3
    def __bool__(self) -> bool: ...
    def __copy__(self) -> IntTag: ...
    def __deepcopy__(self, memo: dict[int, typing.Any] | None = None) -> IntTag: ...
    @typing.overload
    def __eq__(self, other: IntTag) -> bool: ...
    @typing.overload
    def __eq__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    def __float__(self) -> float: ...
    @typing.overload
    def __ge__(self, other: IntTag) -> bool: ...
    @typing.overload
    def __ge__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    @typing.overload
    def __gt__(self, other: IntTag) -> bool: ...
    @typing.overload
    def __gt__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    def __hash__(self) -> int: ...
    def __init__(
        self, value: typing.SupportsInt | typing.SupportsIndex = 0
    ) -> None: ...
    def __int__(self) -> int: ...
    @typing.overload
    def __le__(self, other: IntTag) -> bool: ...
    @typing.overload
    def __le__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    @typing.overload
    def __lt__(self, other: IntTag) -> bool: ...
    @typing.overload
    def __lt__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    def __repr__(self) -> str: ...
    def __str__(self) -> str: ...
    @typing.overload
    def save_to(
        self,
        filepath_or_writeable: None | os.PathLike | str | bytes | Writeable = None,
        /,
        *,
        preset: EncodingPreset = java_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    @typing.overload
    def save_to(
        self,
        filepath_or_writeable: None | os.PathLike | str | bytes | Writeable = None,
        /,
        *,
        compressed: bool = True,
        little_endian: bool = False,
        string_encoding: StringEncoding = mutf8_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    @typing.overload
    def to_nbt(
        self, *, preset: EncodingPreset = java_encoding, name: str | bytes | None = ""
    ) -> bytes: ...
    @typing.overload
    def to_nbt(
        self,
        *,
        compressed: bool = True,
        little_endian: bool = False,
        string_encoding: StringEncoding = mutf8_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    def to_snbt(
        self, indent: None | typing.SupportsInt | typing.SupportsIndex | str = None
    ) -> str: ...
    @property
    def py_data(self) -> typing.Any:
        """
        A python representation of the class. Note that the return type is undefined and may change in the future.

        You would be better off using the py_{type} or np_array properties if you require a fixed type.
        This is here for convenience to get a python representation under the same property name.
        """

    @property
    def py_int(self) -> int:
        """
        A python int representation of the class.

        The returned data is immutable so changes will not mirror the instance.
        """

class LongTag(AbstractBaseIntTag):
    """
    An 8 byte integer class.

    Can Store numbers between -(2^63) and (2^63 - 1)
    """

    tag_id: typing.ClassVar[int] = 4
    def __bool__(self) -> bool: ...
    def __copy__(self) -> LongTag: ...
    def __deepcopy__(self, memo: dict[int, typing.Any] | None = None) -> LongTag: ...
    @typing.overload
    def __eq__(self, other: LongTag) -> bool: ...
    @typing.overload
    def __eq__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    def __float__(self) -> float: ...
    @typing.overload
    def __ge__(self, other: LongTag) -> bool: ...
    @typing.overload
    def __ge__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    @typing.overload
    def __gt__(self, other: LongTag) -> bool: ...
    @typing.overload
    def __gt__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    def __hash__(self) -> int: ...
    def __init__(
        self, value: typing.SupportsInt | typing.SupportsIndex = 0
    ) -> None: ...
    def __int__(self) -> int: ...
    @typing.overload
    def __le__(self, other: LongTag) -> bool: ...
    @typing.overload
    def __le__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    @typing.overload
    def __lt__(self, other: LongTag) -> bool: ...
    @typing.overload
    def __lt__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    def __repr__(self) -> str: ...
    def __str__(self) -> str: ...
    @typing.overload
    def save_to(
        self,
        filepath_or_writeable: None | os.PathLike | str | bytes | Writeable = None,
        /,
        *,
        preset: EncodingPreset = java_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    @typing.overload
    def save_to(
        self,
        filepath_or_writeable: None | os.PathLike | str | bytes | Writeable = None,
        /,
        *,
        compressed: bool = True,
        little_endian: bool = False,
        string_encoding: StringEncoding = mutf8_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    @typing.overload
    def to_nbt(
        self, *, preset: EncodingPreset = java_encoding, name: str | bytes | None = ""
    ) -> bytes: ...
    @typing.overload
    def to_nbt(
        self,
        *,
        compressed: bool = True,
        little_endian: bool = False,
        string_encoding: StringEncoding = mutf8_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    def to_snbt(
        self, indent: None | typing.SupportsInt | typing.SupportsIndex | str = None
    ) -> str: ...
    @property
    def py_data(self) -> typing.Any:
        """
        A python representation of the class. Note that the return type is undefined and may change in the future.

        You would be better off using the py_{type} or np_array properties if you require a fixed type.
        This is here for convenience to get a python representation under the same property name.
        """

    @property
    def py_int(self) -> int:
        """
        A python int representation of the class.

        The returned data is immutable so changes will not mirror the instance.
        """

class FloatTag(AbstractBaseFloatTag):
    """
    A 32 bit float class.
    """

    tag_id: typing.ClassVar[int] = 5
    def __bool__(self) -> bool: ...
    def __copy__(self) -> FloatTag: ...
    def __deepcopy__(self, memo: dict[int, typing.Any] | None = None) -> FloatTag: ...
    @typing.overload
    def __eq__(self, other: FloatTag) -> bool: ...
    @typing.overload
    def __eq__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    def __float__(self) -> float: ...
    @typing.overload
    def __ge__(self, other: FloatTag) -> bool: ...
    @typing.overload
    def __ge__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    @typing.overload
    def __gt__(self, other: FloatTag) -> bool: ...
    @typing.overload
    def __gt__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    def __hash__(self) -> int: ...
    def __init__(
        self, value: typing.SupportsFloat | typing.SupportsIndex = 0.0
    ) -> None: ...
    def __int__(self) -> int: ...
    @typing.overload
    def __le__(self, other: FloatTag) -> bool: ...
    @typing.overload
    def __le__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    @typing.overload
    def __lt__(self, other: FloatTag) -> bool: ...
    @typing.overload
    def __lt__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    def __repr__(self) -> str: ...
    def __str__(self) -> str: ...
    @typing.overload
    def save_to(
        self,
        filepath_or_writeable: None | os.PathLike | str | bytes | Writeable = None,
        /,
        *,
        preset: EncodingPreset = java_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    @typing.overload
    def save_to(
        self,
        filepath_or_writeable: None | os.PathLike | str | bytes | Writeable = None,
        /,
        *,
        compressed: bool = True,
        little_endian: bool = False,
        string_encoding: StringEncoding = mutf8_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    @typing.overload
    def to_nbt(
        self, *, preset: EncodingPreset = java_encoding, name: str | bytes | None = ""
    ) -> bytes: ...
    @typing.overload
    def to_nbt(
        self,
        *,
        compressed: bool = True,
        little_endian: bool = False,
        string_encoding: StringEncoding = mutf8_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    def to_snbt(
        self, indent: None | typing.SupportsInt | typing.SupportsIndex | str = None
    ) -> str: ...
    @property
    def py_data(self) -> typing.Any:
        """
        A python representation of the class. Note that the return type is undefined and may change in the future.

        You would be better off using the py_{type} or np_array properties if you require a fixed type.
        This is here for convenience to get a python representation under the same property name.
        """

    @property
    def py_float(self) -> float:
        """
        A python float representation of the class.

        The returned data is immutable so changes will not mirror the instance.
        """

class DoubleTag(AbstractBaseFloatTag):
    """
    A 64 bit float class.
    """

    tag_id: typing.ClassVar[int] = 6
    def __bool__(self) -> bool: ...
    def __copy__(self) -> DoubleTag: ...
    def __deepcopy__(self, memo: dict[int, typing.Any] | None = None) -> DoubleTag: ...
    @typing.overload
    def __eq__(self, other: DoubleTag) -> bool: ...
    @typing.overload
    def __eq__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    def __float__(self) -> float: ...
    @typing.overload
    def __ge__(self, other: DoubleTag) -> bool: ...
    @typing.overload
    def __ge__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    @typing.overload
    def __gt__(self, other: DoubleTag) -> bool: ...
    @typing.overload
    def __gt__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    def __hash__(self) -> int: ...
    def __init__(
        self, value: typing.SupportsFloat | typing.SupportsIndex = 0.0
    ) -> None: ...
    def __int__(self) -> int: ...
    @typing.overload
    def __le__(self, other: DoubleTag) -> bool: ...
    @typing.overload
    def __le__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    @typing.overload
    def __lt__(self, other: DoubleTag) -> bool: ...
    @typing.overload
    def __lt__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    def __repr__(self) -> str: ...
    def __str__(self) -> str: ...
    @typing.overload
    def save_to(
        self,
        filepath_or_writeable: None | os.PathLike | str | bytes | Writeable = None,
        /,
        *,
        preset: EncodingPreset = java_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    @typing.overload
    def save_to(
        self,
        filepath_or_writeable: None | os.PathLike | str | bytes | Writeable = None,
        /,
        *,
        compressed: bool = True,
        little_endian: bool = False,
        string_encoding: StringEncoding = mutf8_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    @typing.overload
    def to_nbt(
        self, *, preset: EncodingPreset = java_encoding, name: str | bytes | None = ""
    ) -> bytes: ...
    @typing.overload
    def to_nbt(
        self,
        *,
        compressed: bool = True,
        little_endian: bool = False,
        string_encoding: StringEncoding = mutf8_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    def to_snbt(
        self, indent: None | typing.SupportsInt | typing.SupportsIndex | str = None
    ) -> str: ...
    @property
    def py_data(self) -> typing.Any:
        """
        A python representation of the class. Note that the return type is undefined and may change in the future.

        You would be better off using the py_{type} or np_array properties if you require a fixed type.
        This is here for convenience to get a python representation under the same property name.
        """

    @property
    def py_float(self) -> float:
        """
        A python float representation of the class.

        The returned data is immutable so changes will not mirror the instance.
        """

class StringTag(AbstractBaseImmutableTag):
    """
    A class that behaves like a string.
    """

    tag_id: typing.ClassVar[int] = 8
    def __bool__(self) -> bool: ...
    def __bytes__(self) -> bytes: ...
    def __copy__(self) -> StringTag: ...
    def __deepcopy__(self, memo: dict[int, typing.Any] | None = None) -> StringTag: ...
    @typing.overload
    def __eq__(self, other: StringTag) -> bool: ...
    @typing.overload
    def __eq__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    @typing.overload
    def __ge__(self, other: StringTag) -> bool: ...
    @typing.overload
    def __ge__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    @typing.overload
    def __gt__(self, other: StringTag) -> bool: ...
    @typing.overload
    def __gt__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    def __hash__(self) -> int: ...
    def __init__(self, value: StringTag | str | bytes = "") -> None: ...
    @typing.overload
    def __le__(self, other: StringTag) -> bool: ...
    @typing.overload
    def __le__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    @typing.overload
    def __lt__(self, other: StringTag) -> bool: ...
    @typing.overload
    def __lt__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    def __repr__(self) -> str: ...
    def __str__(self) -> str: ...
    @typing.overload
    def save_to(
        self,
        filepath_or_writeable: None | os.PathLike | str | bytes | Writeable = None,
        /,
        *,
        preset: EncodingPreset = java_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    @typing.overload
    def save_to(
        self,
        filepath_or_writeable: None | os.PathLike | str | bytes | Writeable = None,
        /,
        *,
        compressed: bool = True,
        little_endian: bool = False,
        string_encoding: StringEncoding = mutf8_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    @typing.overload
    def to_nbt(
        self, *, preset: EncodingPreset = java_encoding, name: str | bytes | None = ""
    ) -> bytes: ...
    @typing.overload
    def to_nbt(
        self,
        *,
        compressed: bool = True,
        little_endian: bool = False,
        string_encoding: StringEncoding = mutf8_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    def to_snbt(
        self, indent: None | typing.SupportsInt | typing.SupportsIndex | str = None
    ) -> str: ...
    @property
    def py_bytes(self) -> bytes:
        """
        The bytes stored in the class.
        """

    @property
    def py_data(self) -> typing.Any:
        """
        A python representation of the class. Note that the return type is undefined and may change in the future.

        You would be better off using the py_{type} or np_array properties if you require a fixed type.
        This is here for convenience to get a python representation under the same property name.
        """

    @property
    def py_str(self) -> str:
        """
        The data stored in the class as a python string.

        Any invalid bytes will be escaped to the range U+DC80 to U+DCFF.
        """

class ByteArrayTag(AbstractBaseArrayTag):
    """
    This class stores a fixed size signed 8 bit vector.
    """

    __hash__: typing.ClassVar[None] = None  # type: ignore
    tag_id: typing.ClassVar[int] = 7
    def __contains__(self, item: typing.Any) -> bool: ...
    def __copy__(self) -> ByteArrayTag: ...
    def __deepcopy__(
        self, memo: dict[int, typing.Any] | None = None
    ) -> ByteArrayTag: ...
    @typing.overload
    def __eq__(self, other: ByteArrayTag) -> bool: ...
    @typing.overload
    def __eq__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    @typing.overload
    def __getitem__(self, item: int) -> numpy.int8: ...
    @typing.overload
    def __getitem__(self, item: slice) -> numpy.typing.NDArray[numpy.int8]: ...
    @typing.overload
    def __getitem__(
        self,
        item: (
            collections.abc.Iterable[typing.SupportsInt | typing.SupportsIndex]
            | collections.abc.Iterable[bool]
        ),
    ) -> numpy.typing.NDArray[numpy.int8]: ...
    def __init__(
        self,
        value: collections.abc.Iterable[typing.SupportsInt | typing.SupportsIndex] = (),
    ) -> None: ...
    def __iter__(self) -> collections.abc.Iterator[int]: ...
    def __len__(self) -> int: ...
    def __repr__(self) -> str: ...
    def __reversed__(self) -> collections.abc.Iterator[int]: ...
    @typing.overload
    def __setitem__(
        self, item: int, value: typing.SupportsInt | typing.SupportsIndex
    ) -> None: ...
    @typing.overload
    def __setitem__(
        self,
        item: slice,
        value: collections.abc.Iterable[typing.SupportsInt | typing.SupportsIndex],
    ) -> None: ...
    @typing.overload
    def __setitem__(
        self,
        item: (
            collections.abc.Iterable[typing.SupportsInt | typing.SupportsIndex]
            | collections.abc.Iterable[bool]
        ),
        value: collections.abc.Iterable[typing.SupportsInt | typing.SupportsIndex],
    ) -> None: ...
    def __str__(self) -> str: ...
    @typing.overload
    def save_to(
        self,
        filepath_or_writeable: None | os.PathLike | str | bytes | Writeable = None,
        /,
        *,
        preset: EncodingPreset = java_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    @typing.overload
    def save_to(
        self,
        filepath_or_writeable: None | os.PathLike | str | bytes | Writeable = None,
        /,
        *,
        compressed: bool = True,
        little_endian: bool = False,
        string_encoding: StringEncoding = mutf8_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    @typing.overload
    def to_nbt(
        self, *, preset: EncodingPreset = java_encoding, name: str | bytes | None = ""
    ) -> bytes: ...
    @typing.overload
    def to_nbt(
        self,
        *,
        compressed: bool = True,
        little_endian: bool = False,
        string_encoding: StringEncoding = mutf8_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    def to_snbt(
        self, indent: None | typing.SupportsInt | typing.SupportsIndex | str = None
    ) -> str: ...
    @property
    def np_array(self) -> numpy.typing.NDArray[numpy.int8]:
        """
        A numpy array holding the same internal data.

        Changes to the array will also modify the internal state.
        """

    @property
    def py_data(self) -> typing.Any:
        """
        A python representation of the class. Note that the return type is undefined and may change in the future.

        You would be better off using the py_{type} or np_array properties if you require a fixed type.
        This is here for convenience to get a python representation under the same property name.
        """

class IntArrayTag(AbstractBaseArrayTag):
    """
    This class stores a fixed size signed 32 bit vector.
    """

    __hash__: typing.ClassVar[None] = None  # type: ignore
    tag_id: typing.ClassVar[int] = 11
    def __contains__(self, item: typing.Any) -> bool: ...
    def __copy__(self) -> IntArrayTag: ...
    def __deepcopy__(
        self, memo: dict[int, typing.Any] | None = None
    ) -> IntArrayTag: ...
    @typing.overload
    def __eq__(self, other: IntArrayTag) -> bool: ...
    @typing.overload
    def __eq__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    @typing.overload
    def __getitem__(self, item: int) -> numpy.int32: ...
    @typing.overload
    def __getitem__(self, item: slice) -> numpy.typing.NDArray[numpy.int32]: ...
    @typing.overload
    def __getitem__(
        self,
        item: (
            collections.abc.Iterable[typing.SupportsInt | typing.SupportsIndex]
            | collections.abc.Iterable[bool]
        ),
    ) -> numpy.typing.NDArray[numpy.int32]: ...
    def __init__(
        self,
        value: collections.abc.Iterable[typing.SupportsInt | typing.SupportsIndex] = (),
    ) -> None: ...
    def __iter__(self) -> collections.abc.Iterator[int]: ...
    def __len__(self) -> int: ...
    def __repr__(self) -> str: ...
    def __reversed__(self) -> collections.abc.Iterator[int]: ...
    @typing.overload
    def __setitem__(
        self, item: int, value: typing.SupportsInt | typing.SupportsIndex
    ) -> None: ...
    @typing.overload
    def __setitem__(
        self,
        item: slice,
        value: collections.abc.Iterable[typing.SupportsInt | typing.SupportsIndex],
    ) -> None: ...
    @typing.overload
    def __setitem__(
        self,
        item: (
            collections.abc.Iterable[typing.SupportsInt | typing.SupportsIndex]
            | collections.abc.Iterable[bool]
        ),
        value: collections.abc.Iterable[typing.SupportsInt | typing.SupportsIndex],
    ) -> None: ...
    def __str__(self) -> str: ...
    @typing.overload
    def save_to(
        self,
        filepath_or_writeable: None | os.PathLike | str | bytes | Writeable = None,
        /,
        *,
        preset: EncodingPreset = java_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    @typing.overload
    def save_to(
        self,
        filepath_or_writeable: None | os.PathLike | str | bytes | Writeable = None,
        /,
        *,
        compressed: bool = True,
        little_endian: bool = False,
        string_encoding: StringEncoding = mutf8_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    @typing.overload
    def to_nbt(
        self, *, preset: EncodingPreset = java_encoding, name: str | bytes | None = ""
    ) -> bytes: ...
    @typing.overload
    def to_nbt(
        self,
        *,
        compressed: bool = True,
        little_endian: bool = False,
        string_encoding: StringEncoding = mutf8_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    def to_snbt(
        self, indent: None | typing.SupportsInt | typing.SupportsIndex | str = None
    ) -> str: ...
    @property
    def np_array(self) -> numpy.typing.NDArray[numpy.int32]:
        """
        A numpy array holding the same internal data.

        Changes to the array will also modify the internal state.
        """

    @property
    def py_data(self) -> typing.Any:
        """
        A python representation of the class. Note that the return type is undefined and may change in the future.

        You would be better off using the py_{type} or np_array properties if you require a fixed type.
        This is here for convenience to get a python representation under the same property name.
        """

class LongArrayTag(AbstractBaseArrayTag):
    """
    This class stores a fixed size signed 64 bit vector.
    """

    __hash__: typing.ClassVar[None] = None  # type: ignore
    tag_id: typing.ClassVar[int] = 12
    def __contains__(self, item: typing.Any) -> bool: ...
    def __copy__(self) -> LongArrayTag: ...
    def __deepcopy__(
        self, memo: dict[int, typing.Any] | None = None
    ) -> LongArrayTag: ...
    @typing.overload
    def __eq__(self, other: LongArrayTag) -> bool: ...
    @typing.overload
    def __eq__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    @typing.overload
    def __getitem__(self, item: int) -> numpy.int64: ...
    @typing.overload
    def __getitem__(self, item: slice) -> numpy.typing.NDArray[numpy.int64]: ...
    @typing.overload
    def __getitem__(
        self,
        item: (
            collections.abc.Iterable[typing.SupportsInt | typing.SupportsIndex]
            | collections.abc.Iterable[bool]
        ),
    ) -> numpy.typing.NDArray[numpy.int64]: ...
    def __init__(
        self,
        value: collections.abc.Iterable[typing.SupportsInt | typing.SupportsIndex] = (),
    ) -> None: ...
    def __iter__(self) -> collections.abc.Iterator[int]: ...
    def __len__(self) -> int: ...
    def __repr__(self) -> str: ...
    def __reversed__(self) -> collections.abc.Iterator[int]: ...
    @typing.overload
    def __setitem__(
        self, item: int, value: typing.SupportsInt | typing.SupportsIndex
    ) -> None: ...
    @typing.overload
    def __setitem__(
        self,
        item: slice,
        value: collections.abc.Iterable[typing.SupportsInt | typing.SupportsIndex],
    ) -> None: ...
    @typing.overload
    def __setitem__(
        self,
        item: (
            collections.abc.Iterable[typing.SupportsInt | typing.SupportsIndex]
            | collections.abc.Iterable[bool]
        ),
        value: collections.abc.Iterable[typing.SupportsInt | typing.SupportsIndex],
    ) -> None: ...
    def __str__(self) -> str: ...
    @typing.overload
    def save_to(
        self,
        filepath_or_writeable: None | os.PathLike | str | bytes | Writeable = None,
        /,
        *,
        preset: EncodingPreset = java_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    @typing.overload
    def save_to(
        self,
        filepath_or_writeable: None | os.PathLike | str | bytes | Writeable = None,
        /,
        *,
        compressed: bool = True,
        little_endian: bool = False,
        string_encoding: StringEncoding = mutf8_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    @typing.overload
    def to_nbt(
        self, *, preset: EncodingPreset = java_encoding, name: str | bytes | None = ""
    ) -> bytes: ...
    @typing.overload
    def to_nbt(
        self,
        *,
        compressed: bool = True,
        little_endian: bool = False,
        string_encoding: StringEncoding = mutf8_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    def to_snbt(
        self, indent: None | typing.SupportsInt | typing.SupportsIndex | str = None
    ) -> str: ...
    @property
    def np_array(self) -> numpy.typing.NDArray[numpy.int64]:
        """
        A numpy array holding the same internal data.

        Changes to the array will also modify the internal state.
        """

    @property
    def py_data(self) -> typing.Any:
        """
        A python representation of the class. Note that the return type is undefined and may change in the future.

        You would be better off using the py_{type} or np_array properties if you require a fixed type.
        This is here for convenience to get a python representation under the same property name.
        """

class CompoundTag(AbstractBaseMutableTag):
    """
    A Python wrapper around a C++ unordered map.

    Note that this class is not thread safe and inherits all the limitations of a C++ unordered_map.
    """

    __hash__: typing.ClassVar[None] = None  # type: ignore
    tag_id: typing.ClassVar[int] = 10
    @staticmethod
    def fromkeys(
        keys: collections.abc.Iterable[str | bytes], value: AnyNBT
    ) -> CompoundTag: ...
    def __bool__(self) -> bool: ...
    def __contains__(self, key: str | bytes) -> bool: ...
    def __copy__(self) -> CompoundTag: ...
    def __deepcopy__(
        self, memo: dict[int, typing.Any] | None = None
    ) -> CompoundTag: ...
    def __delitem__(self, key: str | bytes) -> None: ...
    @typing.overload
    def __eq__(self, other: CompoundTag) -> bool: ...
    @typing.overload
    def __eq__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    def __getitem__(self, key: str | bytes) -> AnyNBT: ...
    def __init__(
        self,
        value: (
            SupportsKeysAndGetItem[str | bytes, AnyNBT | AbstractBaseTag]
            | SupportsKeysAndGetItem[str, AnyNBT | AbstractBaseTag]
            | SupportsKeysAndGetItem[bytes, AnyNBT | AbstractBaseTag]
            | collections.abc.Iterable[tuple[str | bytes, AnyNBT]]
        ) = (),
        **kwargs: AnyNBT,
    ) -> None: ...
    def __iter__(self) -> collections.abc.Iterator[str]: ...
    def __len__(self) -> int: ...
    def __repr__(self) -> str: ...
    def __setitem__(self, key: str | bytes, value: AnyNBT) -> None: ...
    def __str__(self) -> str: ...
    def clear(self) -> None: ...
    def get[DefaultT = None, TagT = AnyNBT](
        self, key: str | bytes, default: DefaultT = None, cls: type[TagT] = AnyNBT
    ) -> TagT | DefaultT:
        """
        Get an item from the CompoundTag.

        :param key: The key to get
        :param default: The value to return if the key does not exist or the type is wrong.
        :param cls: The class that the stored tag must inherit from. If the type is incorrect default is returned.
        :return: The tag stored in the CompoundTag if the type is correct else default.
        :raises: KeyError if the key does not exist.
        :raises: TypeError if the stored type is not a subclass of cls.
        """

    @typing.overload
    def get_byte(
        self,
        key: str | bytes,
        default: ByteTag | None,
        raise_errors: typing.Literal[True],
    ) -> ByteTag:
        """
        Get the tag stored in key if it is a ByteTag.

        :param key: The key to get
        :param default: The value to return if the key does not exist or holds the wrong type.
        :param raise_errors: If True, KeyError and TypeError are raise on error.
            If False, default is returned on error.
        :return: The ByteTag.
        :raises: KeyError if the key does not exist and raise_errors is True.
        :raises: TypeError if the stored type is not a ByteTag and raise_errors is True.
        """

    @typing.overload
    def get_byte(
        self, key: str | bytes, *, raise_errors: typing.Literal[True]
    ) -> ByteTag: ...
    @typing.overload
    def get_byte(
        self, key: str | bytes, default: ByteTag, raise_errors: bool = ...
    ) -> ByteTag: ...
    @typing.overload
    def get_byte(
        self,
        key: str | bytes,
        default: ByteTag | None = None,
        raise_errors: bool = False,
    ) -> ByteTag | None: ...
    @typing.overload
    def get_byte_array(
        self,
        key: str | bytes,
        default: ByteArrayTag | None,
        raise_errors: typing.Literal[True],
    ) -> ByteArrayTag:
        """
        Get the tag stored in key if it is a ByteArrayTag.

        :param key: The key to get
        :param default: The value to return if the key does not exist or holds the wrong type.
        :param raise_errors: If True, KeyError and TypeError are raise on error.
            If False, default is returned on error.
        :return: The ByteArrayTag.
        :raises: KeyError if the key does not exist and raise_errors is True.
        :raises: TypeError if the stored type is not a ByteArrayTag and raise_errors is True.
        """

    @typing.overload
    def get_byte_array(
        self, key: str | bytes, *, raise_errors: typing.Literal[True]
    ) -> ByteArrayTag: ...
    @typing.overload
    def get_byte_array(
        self, key: str | bytes, default: ByteArrayTag, raise_errors: bool = ...
    ) -> ByteArrayTag: ...
    @typing.overload
    def get_byte_array(
        self,
        key: str | bytes,
        default: ByteArrayTag | None = None,
        raise_errors: bool = False,
    ) -> ByteArrayTag | None: ...
    @typing.overload
    def get_compound(
        self,
        key: str | bytes,
        default: CompoundTag | None,
        raise_errors: typing.Literal[True],
    ) -> CompoundTag:
        """
        Get the tag stored in key if it is a CompoundTag.

        :param key: The key to get
        :param default: The value to return if the key does not exist or holds the wrong type.
        :param raise_errors: If True, KeyError and TypeError are raise on error.
            If False, default is returned on error.
        :return: The CompoundTag.
        :raises: KeyError if the key does not exist and raise_errors is True.
        :raises: TypeError if the stored type is not a CompoundTag and raise_errors is True.
        """

    @typing.overload
    def get_compound(
        self, key: str | bytes, *, raise_errors: typing.Literal[True]
    ) -> CompoundTag: ...
    @typing.overload
    def get_compound(
        self, key: str | bytes, default: CompoundTag, raise_errors: bool = ...
    ) -> CompoundTag: ...
    @typing.overload
    def get_compound(
        self,
        key: str | bytes,
        default: CompoundTag | None = None,
        raise_errors: bool = False,
    ) -> CompoundTag | None: ...
    @typing.overload
    def get_double(
        self,
        key: str | bytes,
        default: DoubleTag | None,
        raise_errors: typing.Literal[True],
    ) -> DoubleTag:
        """
        Get the tag stored in key if it is a DoubleTag.

        :param key: The key to get
        :param default: The value to return if the key does not exist or holds the wrong type.
        :param raise_errors: If True, KeyError and TypeError are raise on error.
            If False, default is returned on error.
        :return: The DoubleTag.
        :raises: KeyError if the key does not exist and raise_errors is True.
        :raises: TypeError if the stored type is not a DoubleTag and raise_errors is True.
        """

    @typing.overload
    def get_double(
        self, key: str | bytes, *, raise_errors: typing.Literal[True]
    ) -> DoubleTag: ...
    @typing.overload
    def get_double(
        self, key: str | bytes, default: DoubleTag, raise_errors: bool = ...
    ) -> DoubleTag: ...
    @typing.overload
    def get_double(
        self,
        key: str | bytes,
        default: DoubleTag | None = None,
        raise_errors: bool = False,
    ) -> DoubleTag | None: ...
    @typing.overload
    def get_float(
        self,
        key: str | bytes,
        default: FloatTag | None,
        raise_errors: typing.Literal[True],
    ) -> FloatTag:
        """
        Get the tag stored in key if it is a FloatTag.

        :param key: The key to get
        :param default: The value to return if the key does not exist or holds the wrong type.
        :param raise_errors: If True, KeyError and TypeError are raise on error.
            If False, default is returned on error.
        :return: The FloatTag.
        :raises: KeyError if the key does not exist and raise_errors is True.
        :raises: TypeError if the stored type is not a FloatTag and raise_errors is True.
        """

    @typing.overload
    def get_float(
        self, key: str | bytes, *, raise_errors: typing.Literal[True]
    ) -> FloatTag: ...
    @typing.overload
    def get_float(
        self, key: str | bytes, default: FloatTag, raise_errors: bool = ...
    ) -> FloatTag: ...
    @typing.overload
    def get_float(
        self,
        key: str | bytes,
        default: FloatTag | None = None,
        raise_errors: bool = False,
    ) -> FloatTag | None: ...
    @typing.overload
    def get_int(
        self,
        key: str | bytes,
        default: IntTag | None,
        raise_errors: typing.Literal[True],
    ) -> IntTag:
        """
        Get the tag stored in key if it is a IntTag.

        :param key: The key to get
        :param default: The value to return if the key does not exist or holds the wrong type.
        :param raise_errors: If True, KeyError and TypeError are raise on error.
            If False, default is returned on error.
        :return: The IntTag.
        :raises: KeyError if the key does not exist and raise_errors is True.
        :raises: TypeError if the stored type is not a IntTag and raise_errors is True.
        """

    @typing.overload
    def get_int(
        self, key: str | bytes, *, raise_errors: typing.Literal[True]
    ) -> IntTag: ...
    @typing.overload
    def get_int(
        self, key: str | bytes, default: IntTag, raise_errors: bool = ...
    ) -> IntTag: ...
    @typing.overload
    def get_int(
        self,
        key: str | bytes,
        default: IntTag | None = None,
        raise_errors: bool = False,
    ) -> IntTag | None: ...
    @typing.overload
    def get_int_array(
        self,
        key: str | bytes,
        default: IntArrayTag | None,
        raise_errors: typing.Literal[True],
    ) -> IntArrayTag:
        """
        Get the tag stored in key if it is a IntArrayTag.

        :param key: The key to get
        :param default: The value to return if the key does not exist or holds the wrong type.
        :param raise_errors: If True, KeyError and TypeError are raise on error.
            If False, default is returned on error.
        :return: The IntArrayTag.
        :raises: KeyError if the key does not exist and raise_errors is True.
        :raises: TypeError if the stored type is not a IntArrayTag and raise_errors is True.
        """

    @typing.overload
    def get_int_array(
        self, key: str | bytes, *, raise_errors: typing.Literal[True]
    ) -> IntArrayTag: ...
    @typing.overload
    def get_int_array(
        self, key: str | bytes, default: IntArrayTag, raise_errors: bool = ...
    ) -> IntArrayTag: ...
    @typing.overload
    def get_int_array(
        self,
        key: str | bytes,
        default: IntArrayTag | None = None,
        raise_errors: bool = False,
    ) -> IntArrayTag | None: ...
    @typing.overload
    def get_list(
        self,
        key: str | bytes,
        default: ListTag | None,
        raise_errors: typing.Literal[True],
    ) -> ListTag:
        """
        Get the tag stored in key if it is a ListTag.

        :param key: The key to get
        :param default: The value to return if the key does not exist or holds the wrong type.
        :param raise_errors: If True, KeyError and TypeError are raise on error.
            If False, default is returned on error.
        :return: The ListTag.
        :raises: KeyError if the key does not exist and raise_errors is True.
        :raises: TypeError if the stored type is not a ListTag and raise_errors is True.
        """

    @typing.overload
    def get_list(
        self, key: str | bytes, *, raise_errors: typing.Literal[True]
    ) -> ListTag: ...
    @typing.overload
    def get_list(
        self, key: str | bytes, default: ListTag, raise_errors: bool = ...
    ) -> ListTag: ...
    @typing.overload
    def get_list(
        self,
        key: str | bytes,
        default: ListTag | None = None,
        raise_errors: bool = False,
    ) -> ListTag | None: ...
    @typing.overload
    def get_long(
        self,
        key: str | bytes,
        default: LongTag | None,
        raise_errors: typing.Literal[True],
    ) -> LongTag:
        """
        Get the tag stored in key if it is a LongTag.

        :param key: The key to get
        :param default: The value to return if the key does not exist or holds the wrong type.
        :param raise_errors: If True, KeyError and TypeError are raise on error.
            If False, default is returned on error.
        :return: The LongTag.
        :raises: KeyError if the key does not exist and raise_errors is True.
        :raises: TypeError if the stored type is not a LongTag and raise_errors is True.
        """

    @typing.overload
    def get_long(
        self, key: str | bytes, *, raise_errors: typing.Literal[True]
    ) -> LongTag: ...
    @typing.overload
    def get_long(
        self, key: str | bytes, default: LongTag, raise_errors: bool = ...
    ) -> LongTag: ...
    @typing.overload
    def get_long(
        self,
        key: str | bytes,
        default: LongTag | None = None,
        raise_errors: bool = False,
    ) -> LongTag | None: ...
    @typing.overload
    def get_long_array(
        self,
        key: str | bytes,
        default: LongArrayTag | None,
        raise_errors: typing.Literal[True],
    ) -> LongArrayTag:
        """
        Get the tag stored in key if it is a LongArrayTag.

        :param key: The key to get
        :param default: The value to return if the key does not exist or holds the wrong type.
        :param raise_errors: If True, KeyError and TypeError are raise on error.
            If False, default is returned on error.
        :return: The LongArrayTag.
        :raises: KeyError if the key does not exist and raise_errors is True.
        :raises: TypeError if the stored type is not a LongArrayTag and raise_errors is True.
        """

    @typing.overload
    def get_long_array(
        self, key: str | bytes, *, raise_errors: typing.Literal[True]
    ) -> LongArrayTag: ...
    @typing.overload
    def get_long_array(
        self, key: str | bytes, default: LongArrayTag, raise_errors: bool = ...
    ) -> LongArrayTag: ...
    @typing.overload
    def get_long_array(
        self,
        key: str | bytes,
        default: LongArrayTag | None = None,
        raise_errors: bool = False,
    ) -> LongArrayTag | None: ...
    @typing.overload
    def get_short(
        self,
        key: str | bytes,
        default: ShortTag | None,
        raise_errors: typing.Literal[True],
    ) -> ShortTag:
        """
        Get the tag stored in key if it is a ShortTag.

        :param key: The key to get
        :param default: The value to return if the key does not exist or holds the wrong type.
        :param raise_errors: If True, KeyError and TypeError are raise on error.
            If False, default is returned on error.
        :return: The ShortTag.
        :raises: KeyError if the key does not exist and raise_errors is True.
        :raises: TypeError if the stored type is not a ShortTag and raise_errors is True.
        """

    @typing.overload
    def get_short(
        self, key: str | bytes, *, raise_errors: typing.Literal[True]
    ) -> ShortTag: ...
    @typing.overload
    def get_short(
        self, key: str | bytes, default: ShortTag, raise_errors: bool = ...
    ) -> ShortTag: ...
    @typing.overload
    def get_short(
        self,
        key: str | bytes,
        default: ShortTag | None = None,
        raise_errors: bool = False,
    ) -> ShortTag | None: ...
    @typing.overload
    def get_string(
        self,
        key: str | bytes,
        default: StringTag | None,
        raise_errors: typing.Literal[True],
    ) -> StringTag:
        """
        Get the tag stored in key if it is a StringTag.

        :param key: The key to get
        :param default: The value to return if the key does not exist or holds the wrong type.
        :param raise_errors: If True, KeyError and TypeError are raise on error.
            If False, default is returned on error.
        :return: The StringTag.
        :raises: KeyError if the key does not exist and raise_errors is True.
        :raises: TypeError if the stored type is not a StringTag and raise_errors is True.
        """

    @typing.overload
    def get_string(
        self, key: str | bytes, *, raise_errors: typing.Literal[True]
    ) -> StringTag: ...
    @typing.overload
    def get_string(
        self, key: str | bytes, default: StringTag, raise_errors: bool = ...
    ) -> StringTag: ...
    @typing.overload
    def get_string(
        self,
        key: str | bytes,
        default: StringTag | None = None,
        raise_errors: bool = False,
    ) -> StringTag | None: ...
    def items(self) -> collections.abc.ItemsView[str, AnyNBT]: ...
    def keys(self) -> collections.abc.KeysView[str]: ...
    def pop(self, key: str | bytes, default: typing.Any = ...) -> typing.Any: ...
    @typing.overload
    def pop_byte(
        self,
        key: str | bytes,
        default: ByteTag | None,
        raise_errors: typing.Literal[True],
    ) -> ByteTag:
        """
        Remove the specified key and return the corresponding value if it is a ByteTag.

        If the key exists but the type is incorrect, the value will not be removed.

        :param key: The key to get and remove
        :param default: The value to return if the key does not exist or the type is wrong.
        :param raise_errors: If True, KeyError and TypeError are raise on error. If False, default is returned on error.
        :return: The ByteTag.
        :raises: KeyError if the key does not exist and raise_errors is True.
        :raises: TypeError if the stored type is not a ByteTag and raise_errors is True.
        """

    @typing.overload
    def pop_byte(
        self, key: str | bytes, *, raise_errors: typing.Literal[True]
    ) -> ByteTag: ...
    @typing.overload
    def pop_byte(
        self, key: str | bytes, default: ByteTag, raise_errors: bool = ...
    ) -> ByteTag: ...
    @typing.overload
    def pop_byte(
        self,
        key: str | bytes,
        default: ByteTag | None = None,
        raise_errors: bool = False,
    ) -> ByteTag | None: ...
    @typing.overload
    def pop_byte_array(
        self,
        key: str | bytes,
        default: ByteArrayTag | None,
        raise_errors: typing.Literal[True],
    ) -> ByteArrayTag:
        """
        Remove the specified key and return the corresponding value if it is a ByteArrayTag.

        If the key exists but the type is incorrect, the value will not be removed.

        :param key: The key to get and remove
        :param default: The value to return if the key does not exist or the type is wrong.
        :param raise_errors: If True, KeyError and TypeError are raise on error. If False, default is returned on error.
        :return: The ByteArrayTag.
        :raises: KeyError if the key does not exist and raise_errors is True.
        :raises: TypeError if the stored type is not a ByteArrayTag and raise_errors is True.
        """

    @typing.overload
    def pop_byte_array(
        self, key: str | bytes, *, raise_errors: typing.Literal[True]
    ) -> ByteArrayTag: ...
    @typing.overload
    def pop_byte_array(
        self, key: str | bytes, default: ByteArrayTag, raise_errors: bool = ...
    ) -> ByteArrayTag: ...
    @typing.overload
    def pop_byte_array(
        self,
        key: str | bytes,
        default: ByteArrayTag | None = None,
        raise_errors: bool = False,
    ) -> ByteArrayTag | None: ...
    @typing.overload
    def pop_compound(
        self,
        key: str | bytes,
        default: CompoundTag | None,
        raise_errors: typing.Literal[True],
    ) -> CompoundTag:
        """
        Remove the specified key and return the corresponding value if it is a CompoundTag.

        If the key exists but the type is incorrect, the value will not be removed.

        :param key: The key to get and remove
        :param default: The value to return if the key does not exist or the type is wrong.
        :param raise_errors: If True, KeyError and TypeError are raise on error. If False, default is returned on error.
        :return: The CompoundTag.
        :raises: KeyError if the key does not exist and raise_errors is True.
        :raises: TypeError if the stored type is not a CompoundTag and raise_errors is True.
        """

    @typing.overload
    def pop_compound(
        self, key: str | bytes, *, raise_errors: typing.Literal[True]
    ) -> CompoundTag: ...
    @typing.overload
    def pop_compound(
        self, key: str | bytes, default: CompoundTag, raise_errors: bool = ...
    ) -> CompoundTag: ...
    @typing.overload
    def pop_compound(
        self,
        key: str | bytes,
        default: CompoundTag | None = None,
        raise_errors: bool = False,
    ) -> CompoundTag | None: ...
    @typing.overload
    def pop_double(
        self,
        key: str | bytes,
        default: DoubleTag | None,
        raise_errors: typing.Literal[True],
    ) -> DoubleTag:
        """
        Remove the specified key and return the corresponding value if it is a DoubleTag.

        If the key exists but the type is incorrect, the value will not be removed.

        :param key: The key to get and remove
        :param default: The value to return if the key does not exist or the type is wrong.
        :param raise_errors: If True, KeyError and TypeError are raise on error. If False, default is returned on error.
        :return: The DoubleTag.
        :raises: KeyError if the key does not exist and raise_errors is True.
        :raises: TypeError if the stored type is not a DoubleTag and raise_errors is True.
        """

    @typing.overload
    def pop_double(
        self, key: str | bytes, *, raise_errors: typing.Literal[True]
    ) -> DoubleTag: ...
    @typing.overload
    def pop_double(
        self, key: str | bytes, default: DoubleTag, raise_errors: bool = ...
    ) -> DoubleTag: ...
    @typing.overload
    def pop_double(
        self,
        key: str | bytes,
        default: DoubleTag | None = None,
        raise_errors: bool = False,
    ) -> DoubleTag | None: ...
    @typing.overload
    def pop_float(
        self,
        key: str | bytes,
        default: FloatTag | None,
        raise_errors: typing.Literal[True],
    ) -> FloatTag:
        """
        Remove the specified key and return the corresponding value if it is a FloatTag.

        If the key exists but the type is incorrect, the value will not be removed.

        :param key: The key to get and remove
        :param default: The value to return if the key does not exist or the type is wrong.
        :param raise_errors: If True, KeyError and TypeError are raise on error. If False, default is returned on error.
        :return: The FloatTag.
        :raises: KeyError if the key does not exist and raise_errors is True.
        :raises: TypeError if the stored type is not a FloatTag and raise_errors is True.
        """

    @typing.overload
    def pop_float(
        self, key: str | bytes, *, raise_errors: typing.Literal[True]
    ) -> FloatTag: ...
    @typing.overload
    def pop_float(
        self, key: str | bytes, default: FloatTag, raise_errors: bool = ...
    ) -> FloatTag: ...
    @typing.overload
    def pop_float(
        self,
        key: str | bytes,
        default: FloatTag | None = None,
        raise_errors: bool = False,
    ) -> FloatTag | None: ...
    @typing.overload
    def pop_int(
        self,
        key: str | bytes,
        default: IntTag | None,
        raise_errors: typing.Literal[True],
    ) -> IntTag:
        """
        Remove the specified key and return the corresponding value if it is a IntTag.

        If the key exists but the type is incorrect, the value will not be removed.

        :param key: The key to get and remove
        :param default: The value to return if the key does not exist or the type is wrong.
        :param raise_errors: If True, KeyError and TypeError are raise on error. If False, default is returned on error.
        :return: The IntTag.
        :raises: KeyError if the key does not exist and raise_errors is True.
        :raises: TypeError if the stored type is not a IntTag and raise_errors is True.
        """

    @typing.overload
    def pop_int(
        self, key: str | bytes, *, raise_errors: typing.Literal[True]
    ) -> IntTag: ...
    @typing.overload
    def pop_int(
        self, key: str | bytes, default: IntTag, raise_errors: bool = ...
    ) -> IntTag: ...
    @typing.overload
    def pop_int(
        self,
        key: str | bytes,
        default: IntTag | None = None,
        raise_errors: bool = False,
    ) -> IntTag | None: ...
    @typing.overload
    def pop_int_array(
        self,
        key: str | bytes,
        default: IntArrayTag | None,
        raise_errors: typing.Literal[True],
    ) -> IntArrayTag:
        """
        Remove the specified key and return the corresponding value if it is a IntArrayTag.

        If the key exists but the type is incorrect, the value will not be removed.

        :param key: The key to get and remove
        :param default: The value to return if the key does not exist or the type is wrong.
        :param raise_errors: If True, KeyError and TypeError are raise on error. If False, default is returned on error.
        :return: The IntArrayTag.
        :raises: KeyError if the key does not exist and raise_errors is True.
        :raises: TypeError if the stored type is not a IntArrayTag and raise_errors is True.
        """

    @typing.overload
    def pop_int_array(
        self, key: str | bytes, *, raise_errors: typing.Literal[True]
    ) -> IntArrayTag: ...
    @typing.overload
    def pop_int_array(
        self, key: str | bytes, default: IntArrayTag, raise_errors: bool = ...
    ) -> IntArrayTag: ...
    @typing.overload
    def pop_int_array(
        self,
        key: str | bytes,
        default: IntArrayTag | None = None,
        raise_errors: bool = False,
    ) -> IntArrayTag | None: ...
    @typing.overload
    def pop_list(
        self,
        key: str | bytes,
        default: ListTag | None,
        raise_errors: typing.Literal[True],
    ) -> ListTag:
        """
        Remove the specified key and return the corresponding value if it is a ListTag.

        If the key exists but the type is incorrect, the value will not be removed.

        :param key: The key to get and remove
        :param default: The value to return if the key does not exist or the type is wrong.
        :param raise_errors: If True, KeyError and TypeError are raise on error. If False, default is returned on error.
        :return: The ListTag.
        :raises: KeyError if the key does not exist and raise_errors is True.
        :raises: TypeError if the stored type is not a ListTag and raise_errors is True.
        """

    @typing.overload
    def pop_list(
        self, key: str | bytes, *, raise_errors: typing.Literal[True]
    ) -> ListTag: ...
    @typing.overload
    def pop_list(
        self, key: str | bytes, default: ListTag, raise_errors: bool = ...
    ) -> ListTag: ...
    @typing.overload
    def pop_list(
        self,
        key: str | bytes,
        default: ListTag | None = None,
        raise_errors: bool = False,
    ) -> ListTag | None: ...
    @typing.overload
    def pop_long(
        self,
        key: str | bytes,
        default: LongTag | None,
        raise_errors: typing.Literal[True],
    ) -> LongTag:
        """
        Remove the specified key and return the corresponding value if it is a LongTag.

        If the key exists but the type is incorrect, the value will not be removed.

        :param key: The key to get and remove
        :param default: The value to return if the key does not exist or the type is wrong.
        :param raise_errors: If True, KeyError and TypeError are raise on error. If False, default is returned on error.
        :return: The LongTag.
        :raises: KeyError if the key does not exist and raise_errors is True.
        :raises: TypeError if the stored type is not a LongTag and raise_errors is True.
        """

    @typing.overload
    def pop_long(
        self, key: str | bytes, *, raise_errors: typing.Literal[True]
    ) -> LongTag: ...
    @typing.overload
    def pop_long(
        self, key: str | bytes, default: LongTag, raise_errors: bool = ...
    ) -> LongTag: ...
    @typing.overload
    def pop_long(
        self,
        key: str | bytes,
        default: LongTag | None = None,
        raise_errors: bool = False,
    ) -> LongTag | None: ...
    @typing.overload
    def pop_long_array(
        self,
        key: str | bytes,
        default: LongArrayTag | None,
        raise_errors: typing.Literal[True],
    ) -> LongArrayTag:
        """
        Remove the specified key and return the corresponding value if it is a LongArrayTag.

        If the key exists but the type is incorrect, the value will not be removed.

        :param key: The key to get and remove
        :param default: The value to return if the key does not exist or the type is wrong.
        :param raise_errors: If True, KeyError and TypeError are raise on error. If False, default is returned on error.
        :return: The LongArrayTag.
        :raises: KeyError if the key does not exist and raise_errors is True.
        :raises: TypeError if the stored type is not a LongArrayTag and raise_errors is True.
        """

    @typing.overload
    def pop_long_array(
        self, key: str | bytes, *, raise_errors: typing.Literal[True]
    ) -> LongArrayTag: ...
    @typing.overload
    def pop_long_array(
        self, key: str | bytes, default: LongArrayTag, raise_errors: bool = ...
    ) -> LongArrayTag: ...
    @typing.overload
    def pop_long_array(
        self,
        key: str | bytes,
        default: LongArrayTag | None = None,
        raise_errors: bool = False,
    ) -> LongArrayTag | None: ...
    @typing.overload
    def pop_short(
        self,
        key: str | bytes,
        default: ShortTag | None,
        raise_errors: typing.Literal[True],
    ) -> ShortTag:
        """
        Remove the specified key and return the corresponding value if it is a ShortTag.

        If the key exists but the type is incorrect, the value will not be removed.

        :param key: The key to get and remove
        :param default: The value to return if the key does not exist or the type is wrong.
        :param raise_errors: If True, KeyError and TypeError are raise on error. If False, default is returned on error.
        :return: The ShortTag.
        :raises: KeyError if the key does not exist and raise_errors is True.
        :raises: TypeError if the stored type is not a ShortTag and raise_errors is True.
        """

    @typing.overload
    def pop_short(
        self, key: str | bytes, *, raise_errors: typing.Literal[True]
    ) -> ShortTag: ...
    @typing.overload
    def pop_short(
        self, key: str | bytes, default: ShortTag, raise_errors: bool = ...
    ) -> ShortTag: ...
    @typing.overload
    def pop_short(
        self,
        key: str | bytes,
        default: ShortTag | None = None,
        raise_errors: bool = False,
    ) -> ShortTag | None: ...
    @typing.overload
    def pop_string(
        self,
        key: str | bytes,
        default: StringTag | None,
        raise_errors: typing.Literal[True],
    ) -> StringTag:
        """
        Remove the specified key and return the corresponding value if it is a StringTag.

        If the key exists but the type is incorrect, the value will not be removed.

        :param key: The key to get and remove
        :param default: The value to return if the key does not exist or the type is wrong.
        :param raise_errors: If True, KeyError and TypeError are raise on error. If False, default is returned on error.
        :return: The StringTag.
        :raises: KeyError if the key does not exist and raise_errors is True.
        :raises: TypeError if the stored type is not a StringTag and raise_errors is True.
        """

    @typing.overload
    def pop_string(
        self, key: str | bytes, *, raise_errors: typing.Literal[True]
    ) -> StringTag: ...
    @typing.overload
    def pop_string(
        self, key: str | bytes, default: StringTag, raise_errors: bool = ...
    ) -> StringTag: ...
    @typing.overload
    def pop_string(
        self,
        key: str | bytes,
        default: StringTag | None = None,
        raise_errors: bool = False,
    ) -> StringTag | None: ...
    def popitem(self) -> tuple[str, AnyNBT]: ...
    @typing.overload
    def save_to(
        self,
        filepath_or_writeable: None | os.PathLike | str | bytes | Writeable = None,
        /,
        *,
        preset: EncodingPreset = java_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    @typing.overload
    def save_to(
        self,
        filepath_or_writeable: None | os.PathLike | str | bytes | Writeable = None,
        /,
        *,
        compressed: bool = True,
        little_endian: bool = False,
        string_encoding: StringEncoding = mutf8_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    def setdefault(
        self,
        key: str | bytes,
        default: AnyNBT,
        cls: type[AbstractBaseTag] = AbstractBaseTag,
    ) -> AnyNBT: ...
    def setdefault_byte(
        self, key: str | bytes, default: ByteTag | None = None
    ) -> ByteTag:
        """
        Populate key if not defined or value is not ByteTag. Return the value stored.

        If default is a ByteTag then it will be stored under key else a default instance will be created.

        :param key: The key to populate and get
        :param default: The default value to use. If None, the default ByteTag is used.
        :return: The ByteTag stored in key
        """

    def setdefault_byte_array(
        self, key: str | bytes, default: ByteArrayTag | None = None
    ) -> ByteArrayTag:
        """
        Populate key if not defined or value is not ByteArrayTag. Return the value stored.

        If default is a ByteArrayTag then it will be stored under key else a default instance will be created.

        :param key: The key to populate and get
        :param default: The default value to use. If None, the default ByteArrayTag is used.
        :return: The ByteArrayTag stored in key
        """

    def setdefault_compound(
        self, key: str | bytes, default: CompoundTag | None = None
    ) -> CompoundTag:
        """
        Populate key if not defined or value is not CompoundTag. Return the value stored.

        If default is a CompoundTag then it will be stored under key else a default instance will be created.

        :param key: The key to populate and get
        :param default: The default value to use. If None, the default CompoundTag is used.
        :return: The CompoundTag stored in key
        """

    def setdefault_double(
        self, key: str | bytes, default: DoubleTag | None = None
    ) -> DoubleTag:
        """
        Populate key if not defined or value is not DoubleTag. Return the value stored.

        If default is a DoubleTag then it will be stored under key else a default instance will be created.

        :param key: The key to populate and get
        :param default: The default value to use. If None, the default DoubleTag is used.
        :return: The DoubleTag stored in key
        """

    def setdefault_float(
        self, key: str | bytes, default: FloatTag | None = None
    ) -> FloatTag:
        """
        Populate key if not defined or value is not FloatTag. Return the value stored.

        If default is a FloatTag then it will be stored under key else a default instance will be created.

        :param key: The key to populate and get
        :param default: The default value to use. If None, the default FloatTag is used.
        :return: The FloatTag stored in key
        """

    def setdefault_int(self, key: str | bytes, default: IntTag | None = None) -> IntTag:
        """
        Populate key if not defined or value is not IntTag. Return the value stored.

        If default is a IntTag then it will be stored under key else a default instance will be created.

        :param key: The key to populate and get
        :param default: The default value to use. If None, the default IntTag is used.
        :return: The IntTag stored in key
        """

    def setdefault_int_array(
        self, key: str | bytes, default: IntArrayTag | None = None
    ) -> IntArrayTag:
        """
        Populate key if not defined or value is not IntArrayTag. Return the value stored.

        If default is a IntArrayTag then it will be stored under key else a default instance will be created.

        :param key: The key to populate and get
        :param default: The default value to use. If None, the default IntArrayTag is used.
        :return: The IntArrayTag stored in key
        """

    def setdefault_list(
        self, key: str | bytes, default: ListTag | None = None
    ) -> ListTag:
        """
        Populate key if not defined or value is not ListTag. Return the value stored.

        If default is a ListTag then it will be stored under key else a default instance will be created.

        :param key: The key to populate and get
        :param default: The default value to use. If None, the default ListTag is used.
        :return: The ListTag stored in key
        """

    def setdefault_long(
        self, key: str | bytes, default: LongTag | None = None
    ) -> LongTag:
        """
        Populate key if not defined or value is not LongTag. Return the value stored.

        If default is a LongTag then it will be stored under key else a default instance will be created.

        :param key: The key to populate and get
        :param default: The default value to use. If None, the default LongTag is used.
        :return: The LongTag stored in key
        """

    def setdefault_long_array(
        self, key: str | bytes, default: LongArrayTag | None = None
    ) -> LongArrayTag:
        """
        Populate key if not defined or value is not LongArrayTag. Return the value stored.

        If default is a LongArrayTag then it will be stored under key else a default instance will be created.

        :param key: The key to populate and get
        :param default: The default value to use. If None, the default LongArrayTag is used.
        :return: The LongArrayTag stored in key
        """

    def setdefault_short(
        self, key: str | bytes, default: ShortTag | None = None
    ) -> ShortTag:
        """
        Populate key if not defined or value is not ShortTag. Return the value stored.

        If default is a ShortTag then it will be stored under key else a default instance will be created.

        :param key: The key to populate and get
        :param default: The default value to use. If None, the default ShortTag is used.
        :return: The ShortTag stored in key
        """

    def setdefault_string(
        self, key: str | bytes, default: StringTag | None = None
    ) -> StringTag:
        """
        Populate key if not defined or value is not StringTag. Return the value stored.

        If default is a StringTag then it will be stored under key else a default instance will be created.

        :param key: The key to populate and get
        :param default: The default value to use. If None, the default StringTag is used.
        :return: The StringTag stored in key
        """

    @typing.overload
    def to_nbt(
        self, *, preset: EncodingPreset = java_encoding, name: str | bytes | None = ""
    ) -> bytes: ...
    @typing.overload
    def to_nbt(
        self,
        *,
        compressed: bool = True,
        little_endian: bool = False,
        string_encoding: StringEncoding = mutf8_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    def to_snbt(
        self, indent: None | typing.SupportsInt | typing.SupportsIndex | str = None
    ) -> str: ...
    def update(
        self,
        other: (
            SupportsKeysAndGetItem[str | bytes, AnyNBT | AbstractBaseTag]
            | SupportsKeysAndGetItem[str, AnyNBT | AbstractBaseTag]
            | SupportsKeysAndGetItem[bytes, AnyNBT | AbstractBaseTag]
            | collections.abc.Iterable[tuple[str | bytes, AnyNBT]]
        ) = (),
        /,
        **kwargs: AnyNBT,
    ) -> None: ...
    def values(self) -> collections.abc.ValuesView[AnyNBT]: ...
    @property
    def py_data(self) -> typing.Any:
        """
        A python representation of the class. Note that the return type is undefined and may change in the future.

        You would be better off using the py_{type} or np_array properties if you require a fixed type.
        This is here for convenience to get a python representation under the same property name.
        """

    @property
    def py_dict(self) -> dict[str | bytes, AnyNBT]:
        """
        A shallow copy of the CompoundTag as a python dictionary.
        """

class ListTag[
    TagT: (
        ByteTag,
        ShortTag,
        IntTag,
        LongTag,
        FloatTag,
        DoubleTag,
        ByteArrayTag,
        StringTag,
        ListTag,
        CompoundTag,
        IntArrayTag,
        LongArrayTag,
        ByteTag
        | ShortTag
        | IntTag
        | LongTag
        | FloatTag
        | DoubleTag
        | ByteArrayTag
        | StringTag
        | ListTag
        | CompoundTag
        | IntArrayTag
        | LongArrayTag,
    ) = ByteTag
    | ShortTag
    | IntTag
    | LongTag
    | FloatTag
    | DoubleTag
    | ByteArrayTag
    | StringTag
    | ListTag
    | CompoundTag
    | IntArrayTag
    | LongArrayTag
](AbstractBaseMutableTag):
    """
    A Python wrapper around a C++ vector.

    All contained data must be of the same NBT data type.
    """

    __hash__: typing.ClassVar[None] = None  # type: ignore
    tag_id: typing.ClassVar[int] = 9
    def __bool__(self) -> bool: ...
    def __contains__(self, item: TagT) -> bool: ...
    def __copy__(self) -> typing.Self: ...
    def __deepcopy__(
        self, memo: dict[int, typing.Any] | None = None
    ) -> typing.Self: ...
    @typing.overload
    def __delitem__(self, item: typing.SupportsInt | typing.SupportsIndex) -> None: ...
    @typing.overload
    def __delitem__(self, item: slice) -> None: ...
    @typing.overload
    def __eq__(self, other: ListTag) -> bool: ...
    @typing.overload
    def __eq__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    @typing.overload
    def __getitem__(self, item: typing.SupportsInt | typing.SupportsIndex) -> TagT: ...
    @typing.overload
    def __getitem__(self, item: slice) -> list[TagT]: ...
    def __iadd__(self, tags: collections.abc.Iterable[TagT]) -> typing.Self: ...
    def __init__(
        self,
        tags: collections.abc.Iterable[TagT] = (),
        element_tag_id: typing.SupportsInt | typing.SupportsIndex = 1,
    ) -> None: ...
    def __iter__(self) -> collections.abc.Iterator[TagT]: ...
    def __len__(self) -> int: ...
    def __repr__(self) -> str: ...
    def __reversed__(self) -> collections.abc.Iterator[TagT]: ...
    @typing.overload
    def __setitem__(
        self, index: typing.SupportsInt | typing.SupportsIndex, tag: TagT
    ) -> None: ...
    @typing.overload
    def __setitem__(
        self, item: slice, tags: collections.abc.Iterable[TagT]
    ) -> None: ...
    def __str__(self) -> str: ...
    def append(self, tag: TagT) -> None: ...
    def clear(self) -> None: ...
    def copy(self) -> typing.Self: ...
    def count(self, tag: TagT) -> int: ...
    def extend(self, tags: collections.abc.Iterable[TagT]) -> None: ...
    def get_byte(self, index: typing.SupportsInt | typing.SupportsIndex) -> ByteTag:
        """
        Get the tag at index if it is a ByteTag.

        :param index: The index to get
        :return: The ByteTag.
        :raises: IndexError if the index is outside the list.
        :raises: TypeError if the stored type is not a ByteTag
        """

    def get_byte_array(
        self, index: typing.SupportsInt | typing.SupportsIndex
    ) -> ByteArrayTag:
        """
        Get the tag at index if it is a ByteArrayTag.

        :param index: The index to get
        :return: The ByteArrayTag.
        :raises: IndexError if the index is outside the list.
        :raises: TypeError if the stored type is not a ByteArrayTag
        """

    def get_compound(
        self, index: typing.SupportsInt | typing.SupportsIndex
    ) -> CompoundTag:
        """
        Get the tag at index if it is a CompoundTag.

        :param index: The index to get
        :return: The CompoundTag.
        :raises: IndexError if the index is outside the list.
        :raises: TypeError if the stored type is not a CompoundTag
        """

    def get_double(self, index: typing.SupportsInt | typing.SupportsIndex) -> DoubleTag:
        """
        Get the tag at index if it is a DoubleTag.

        :param index: The index to get
        :return: The DoubleTag.
        :raises: IndexError if the index is outside the list.
        :raises: TypeError if the stored type is not a DoubleTag
        """

    def get_float(self, index: typing.SupportsInt | typing.SupportsIndex) -> FloatTag:
        """
        Get the tag at index if it is a FloatTag.

        :param index: The index to get
        :return: The FloatTag.
        :raises: IndexError if the index is outside the list.
        :raises: TypeError if the stored type is not a FloatTag
        """

    def get_int(self, index: typing.SupportsInt | typing.SupportsIndex) -> IntTag:
        """
        Get the tag at index if it is a IntTag.

        :param index: The index to get
        :return: The IntTag.
        :raises: IndexError if the index is outside the list.
        :raises: TypeError if the stored type is not a IntTag
        """

    def get_int_array(
        self, index: typing.SupportsInt | typing.SupportsIndex
    ) -> IntArrayTag:
        """
        Get the tag at index if it is a IntArrayTag.

        :param index: The index to get
        :return: The IntArrayTag.
        :raises: IndexError if the index is outside the list.
        :raises: TypeError if the stored type is not a IntArrayTag
        """

    def get_list(self, index: typing.SupportsInt | typing.SupportsIndex) -> ListTag:
        """
        Get the tag at index if it is a ListTag.

        :param index: The index to get
        :return: The ListTag.
        :raises: IndexError if the index is outside the list.
        :raises: TypeError if the stored type is not a ListTag
        """

    def get_long(self, index: typing.SupportsInt | typing.SupportsIndex) -> LongTag:
        """
        Get the tag at index if it is a LongTag.

        :param index: The index to get
        :return: The LongTag.
        :raises: IndexError if the index is outside the list.
        :raises: TypeError if the stored type is not a LongTag
        """

    def get_long_array(
        self, index: typing.SupportsInt | typing.SupportsIndex
    ) -> LongArrayTag:
        """
        Get the tag at index if it is a LongArrayTag.

        :param index: The index to get
        :return: The LongArrayTag.
        :raises: IndexError if the index is outside the list.
        :raises: TypeError if the stored type is not a LongArrayTag
        """

    def get_short(self, index: typing.SupportsInt | typing.SupportsIndex) -> ShortTag:
        """
        Get the tag at index if it is a ShortTag.

        :param index: The index to get
        :return: The ShortTag.
        :raises: IndexError if the index is outside the list.
        :raises: TypeError if the stored type is not a ShortTag
        """

    def get_string(self, index: typing.SupportsInt | typing.SupportsIndex) -> StringTag:
        """
        Get the tag at index if it is a StringTag.

        :param index: The index to get
        :return: The StringTag.
        :raises: IndexError if the index is outside the list.
        :raises: TypeError if the stored type is not a StringTag
        """

    def index(
        self,
        tag: TagT,
        start: typing.SupportsInt | typing.SupportsIndex = 0,
        stop: typing.SupportsInt | typing.SupportsIndex = 9223372036854775807,
    ) -> int: ...
    def insert(
        self, index: typing.SupportsInt | typing.SupportsIndex, tag: TagT
    ) -> None: ...
    def pop(self, index: typing.SupportsInt | typing.SupportsIndex = -1) -> TagT: ...
    def remove(self, tag: TagT) -> None: ...
    def reverse(self) -> None: ...
    @typing.overload
    def save_to(
        self,
        filepath_or_writeable: None | os.PathLike | str | bytes | Writeable = None,
        /,
        *,
        preset: EncodingPreset = java_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    @typing.overload
    def save_to(
        self,
        filepath_or_writeable: None | os.PathLike | str | bytes | Writeable = None,
        /,
        *,
        compressed: bool = True,
        little_endian: bool = False,
        string_encoding: StringEncoding = mutf8_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    @typing.overload
    def to_nbt(
        self, *, preset: EncodingPreset = java_encoding, name: str | bytes | None = ""
    ) -> bytes: ...
    @typing.overload
    def to_nbt(
        self,
        *,
        compressed: bool = True,
        little_endian: bool = False,
        string_encoding: StringEncoding = mutf8_encoding,
        name: str | bytes | None = "",
    ) -> bytes: ...
    def to_snbt(
        self, indent: None | typing.SupportsInt | typing.SupportsIndex | str = None
    ) -> str: ...
    @property
    def element_class(self) -> type[TagT] | None:
        """
        The python class for the tag type contained in this list or None if the list tag is in the 0 state.
        """

    @property
    def element_tag_id(self) -> int:
        """
        The numerical id of the element type in this list.

        Will be an int in the range 0-12.
        """

    @property
    def py_data(self) -> typing.Any:
        """
        A python representation of the class. Note that the return type is undefined and may change in the future.

        You would be better off using the py_{type} or np_array properties if you require a fixed type.
        This is here for convenience to get a python representation under the same property name.
        """

    @property
    def py_list(self) -> list[TagT]:
        """
        A python list representation of the class.

        The returned list is a shallow copy of the class, meaning changes will not mirror the instance.
        Use the public API to modify the internal data.
        """

class NamedTag(tuple[str, AnyNBT]):
    __hash__: typing.ClassVar[None] = None  # type: ignore
    tag: AnyNBT
    def __copy__(self) -> NamedTag: ...
    def __deepcopy__(self, memo: dict[int, typing.Any] | None = None) -> NamedTag: ...
    @typing.overload
    def __eq__(self, other: NamedTag) -> bool: ...
    @typing.overload
    def __eq__(self, other: typing.Any) -> bool | types.NotImplementedType: ...
    def __init__(self, tag: AnyNBT | None = None, name: str | bytes = "") -> None: ...
    def __repr__(self) -> str: ...
    @typing.overload
    def save_to(
        self,
        filepath_or_writeable: None | os.PathLike | str | bytes | Writeable = None,
        /,
        *,
        preset: EncodingPreset = java_encoding,
    ) -> bytes:
        """
        Convert the data to the binary NBT format. Optionally write to a file.

        If filepath_or_writeable is a valid file path in string form the data will be written to that file.

        If filepath_or_writeable is a file like object the bytes will be written to it using .write method.

        :param filepath_or_writeable: A path or writeable object to write the data to.
        :param preset: A class containing endianness and encoding presets.
        :return: The binary NBT representation of the class.
        """

    @typing.overload
    def save_to(
        self,
        filepath_or_writeable: None | os.PathLike | str | bytes | Writeable = None,
        /,
        *,
        compressed: bool = True,
        little_endian: bool = False,
        string_encoding: StringEncoding = mutf8_encoding,
    ) -> bytes:
        """
        Convert the data to the binary NBT format. Optionally write to a file.

        If filepath_or_writeable is a valid file path in string form the data will be written to that file.

        If filepath_or_writeable is a file like object the bytes will be written to it using .write method.

        :param filepath_or_writeable: A path or writeable object to write the data to.
        :param compressed: Should the bytes be compressed with gzip.
        :param little_endian: Should the bytes be saved in little endian format. Ignored if preset is defined.
        :param string_encoding: The StringEncoding to use. Ignored if preset is defined.
        :return: The binary NBT representation of the class.
        """

    @typing.overload
    def to_nbt(self, *, preset: EncodingPreset = java_encoding) -> bytes:
        """
        Get the data in binary NBT format.

        :param preset: A class containing endianness and encoding presets.
        :return: The binary NBT representation of the class.
        """

    @typing.overload
    def to_nbt(
        self,
        *,
        compressed: bool = True,
        little_endian: bool = False,
        string_encoding: StringEncoding = mutf8_encoding,
    ) -> bytes:
        """
        Get the data in binary NBT format.

        :param compressed: Should the bytes be compressed with gzip.
        :param little_endian: Should the bytes be saved in little endian format. Ignored if preset is defined.
        :param string_encoding: The StringEncoding to use. Ignored if preset is defined.
        :return: The binary NBT representation of the class.
        """

    def to_snbt(
        self, indent: None | typing.SupportsInt | typing.SupportsIndex | str = None
    ) -> str:
        """
        Convert the data to the Stringified NBT format.

        :param indent:
            If None (the default) the SNBT will be on one line.
            If an int will be multi-line SNBT with this many spaces per indentation.
            If a string will be multi-line SNBT with this string as the indentation.
        :return: The SNBT string.
        """

    @property
    def byte(self) -> ByteTag:
        """
        Get the tag if it is a ByteTag.

        :return: The ByteTag.
        :raises: TypeError if the stored type is not a ByteTag
        """

    @property
    def byte_array(self) -> ByteArrayTag:
        """
        Get the tag if it is a ByteArrayTag.

        :return: The ByteArrayTag.
        :raises: TypeError if the stored type is not a ByteArrayTag
        """

    @property
    def compound(self) -> CompoundTag:
        """
        Get the tag if it is a CompoundTag.

        :return: The CompoundTag.
        :raises: TypeError if the stored type is not a CompoundTag
        """

    @property
    def double(self) -> DoubleTag:
        """
        Get the tag if it is a DoubleTag.

        :return: The DoubleTag.
        :raises: TypeError if the stored type is not a DoubleTag
        """

    @property
    def float(self) -> FloatTag:
        """
        Get the tag if it is a FloatTag.

        :return: The FloatTag.
        :raises: TypeError if the stored type is not a FloatTag
        """

    @property
    def int(self) -> IntTag:
        """
        Get the tag if it is a IntTag.

        :return: The IntTag.
        :raises: TypeError if the stored type is not a IntTag
        """

    @property
    def int_array(self) -> IntArrayTag:
        """
        Get the tag if it is a IntArrayTag.

        :return: The IntArrayTag.
        :raises: TypeError if the stored type is not a IntArrayTag
        """

    @property
    def list(self) -> ListTag:
        """
        Get the tag if it is a ListTag.

        :return: The ListTag.
        :raises: TypeError if the stored type is not a ListTag
        """

    @property
    def long(self) -> LongTag:
        """
        Get the tag if it is a LongTag.

        :return: The LongTag.
        :raises: TypeError if the stored type is not a LongTag
        """

    @property
    def long_array(self) -> LongArrayTag:
        """
        Get the tag if it is a LongArrayTag.

        :return: The LongArrayTag.
        :raises: TypeError if the stored type is not a LongArrayTag
        """

    @property
    def name(self) -> str: ...
    @name.setter
    def name(self, name: str | bytes) -> None: ...
    @property
    def short(self) -> ShortTag:
        """
        Get the tag if it is a ShortTag.

        :return: The ShortTag.
        :raises: TypeError if the stored type is not a ShortTag
        """

    @property
    def string(self) -> StringTag:
        """
        Get the tag if it is a StringTag.

        :return: The StringTag.
        :raises: TypeError if the stored type is not a StringTag
        """

class ReadOffset:
    def __init__(
        self, offset: typing.SupportsInt | typing.SupportsIndex = 0
    ) -> None: ...
    def __repr__(self) -> str: ...
    @property
    def offset(self) -> int: ...

@typing.overload
def read_nbt(
    buffer_filepath_or_readable: (
        collections.abc.Buffer | os.PathLike | str | bytes | Readable
    ),
    /,
    *,
    preset: EncodingPreset = java_encoding,
    named: bool = True,
    read_offset: ReadOffset | None = None,
) -> NamedTag:
    """
    Load one binary NBT object.

    :param buffer_filepath_or_readable: A string path to a file on disk, a bytes or memory view object containing the binary NBT or a file-like object to read the binary data from.
    :param preset: The encoding preset. If this is defined little_endian and string_encoding have no effect.
    :param named: If the tag to read is named, if not, return NamedTag with empty name.
    :param read_offset: Optional ReadOffset object to get read end offset.
    :raises: IndexError if the data is not long enough.
    """

@typing.overload
def read_nbt(
    buffer_filepath_or_readable: (
        collections.abc.Buffer | os.PathLike | str | bytes | Readable
    ),
    /,
    *,
    compressed: bool = True,
    little_endian: bool = False,
    string_encoding: StringEncoding = mutf8_encoding,
    named: bool = True,
    read_offset: ReadOffset | None = None,
) -> NamedTag:
    """
    Load one binary NBT object.

    :param buffer_filepath_or_readable: A string path to a file on disk, a bytes or memory view object containing the binary NBT or a file-like object to read the binary data from.
    :param compressed: Is the binary data gzip compressed.
    :param little_endian: Are the numerical values stored as little endian. True for Bedrock, False for Java.
    :param string_encoding: The bytes decoder function to parse strings. mutf8_encoding for Java, utf8_escape_encoding for Bedrock.
    :param named: If the tag to read is named, if not, return NamedTag with empty name.
    :param read_offset: Optional ReadOffset object to get read end offset.
    :raises: IndexError if the data is not long enough.
    """

@typing.overload
def read_nbt_array(
    buffer_filepath_or_readable: (
        collections.abc.Buffer | os.PathLike | str | bytes | Readable
    ),
    /,
    *,
    count: typing.SupportsInt | typing.SupportsIndex = 1,
    preset: EncodingPreset = java_encoding,
    named: bool = True,
    read_offset: ReadOffset | None = None,
) -> list[NamedTag]:
    """
    Load an array of binary NBT objects from a contiguous buffer.

    :param buffer_filepath_or_readable: A string path to a file on disk, a bytes or memory view object containing the binary NBT or a file-like object to read the binary data from.
    :param count: The number of binary NBT objects to read. Use -1 to exhaust the buffer.
    :param preset: The encoding preset. If this is defined little_endian and string_encoding have no effect.
    :param named: If the tags to read are named, if not, return NamedTags with empty name.
    :param read_offset: Optional ReadOffset object to get read end offset.
    :raises: IndexError if the data is not long enough.
    """

@typing.overload
def read_nbt_array(
    buffer_filepath_or_readable: (
        collections.abc.Buffer | os.PathLike | str | bytes | Readable
    ),
    /,
    *,
    count: typing.SupportsInt | typing.SupportsIndex = 1,
    compressed: bool = True,
    little_endian: bool = False,
    string_encoding: StringEncoding = mutf8_encoding,
    named: bool = True,
    read_offset: ReadOffset | None = None,
) -> list[NamedTag]:
    """
    Load an array of binary NBT objects from a contiguous buffer.

    :param buffer_filepath_or_readable: A string path to a file on disk, a bytes or memory view object containing the binary NBT or a file-like object to read the binary data from.
    :param count: The number of binary NBT objects to read. Use -1 to exhaust the buffer.
    :param compressed: Is the binary data gzip compressed. This only supports the whole buffer compressed as one.
    :param little_endian: Are the numerical values stored as little endian. True for Bedrock, False for Java.
    :param string_encoding: The bytes decoder function to parse strings. mutf8.decode_modified_utf8 for Java, amulet.nbt.utf8_escape_decoder for Bedrock.
    :param named: If the tags to read are named, if not, return NamedTags with empty name.
    :param read_offset: Optional ReadOffset object to get read end offset.
    :raises: IndexError if the data is not long enough.
    """

def read_snbt(snbt: str) -> AnyNBT:
    """
    Parse Stringified NBT.

    :param snbt: The SNBT string to parse.
    :return: The tag
    :raises: ValueError if the SNBT format is invalid.
    :raises: IndexError if the data overflows the given string.
    """

AnyNBT: typing.TypeAlias = (
    ByteTag
    | ShortTag
    | IntTag
    | LongTag
    | FloatTag
    | DoubleTag
    | StringTag
    | ListTag
    | CompoundTag
    | ByteArrayTag
    | IntArrayTag
    | LongArrayTag
)
ArrayType: typing.TypeAlias = ByteArrayTag | IntArrayTag | LongArrayTag
FloatType: typing.TypeAlias = FloatTag | DoubleTag
IntType: typing.TypeAlias = ByteTag | ShortTag | IntTag | LongTag
NumberType: typing.TypeAlias = (
    ByteTag | ShortTag | IntTag | LongTag | FloatTag | DoubleTag
)
__version__: str
bedrock_encoding: EncodingPreset
compiler_config: dict
java_encoding: EncodingPreset
mutf8_encoding: StringEncoding
utf8_encoding: StringEncoding
utf8_escape_encoding: StringEncoding
TAG_Byte = ByteTag
TAG_Short = ShortTag
TAG_Int = IntTag
TAG_Long = LongTag
TAG_Float = FloatTag
TAG_Double = DoubleTag
TAG_Byte_Array = ByteArrayTag
TAG_String = StringTag
TAG_List = ListTag
TAG_Compound = CompoundTag
TAG_Int_Array = IntArrayTag
TAG_Long_Array = LongArrayTag
