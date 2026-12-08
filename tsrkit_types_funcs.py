"""مولّد تلقائياً — مكتبة tsrkit_types لـ APL.

مكتبة tsrkit_types للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tsrkit_types، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TSRKIT_TYPES_FUNCS = {
    "تسركيت_أنواع_بايتات_بايتات": "tsrkit_types.bytes.Bytes",
    "تسركيت_أنواع_بايتات_بايتات_تشيك_ميتا": "tsrkit_types.bytes.BytesCheckMeta",
    "تسركيت_أنواع_بايتات_بايتات_ديكود_فروم": "tsrkit_types.bytes.Bytes.decode_from",
    "تسركيت_أنواع_بايتات_بايتات_ينكود_حجم": "tsrkit_types.bytes.Bytes.encode_size",
    "تسركيت_أنواع_بايتات_بايتات_ينكود_ينتو": "tsrkit_types.bytes.Bytes.encode_into",
    "تسركيت_أنواع_بايتات_كومون_بايتات_ميكسين": "tsrkit_types.bytes_common.BytesMixin",
    "تسركيت_أنواع_بايتات_كومون_بايتات_ميكسين_إلى_بيتس": "tsrkit_types.bytes_common.BytesMixin.to_bits",
    "تسركيت_أنواع_بايتات_كومون_بايتات_ميكسين_إلى_جسون": "tsrkit_types.bytes_common.BytesMixin.to_json",
    "تسركيت_أنواع_بايتات_كومون_بايتات_ميكسين_شريحة_بيتس": "tsrkit_types.bytes_common.BytesMixin.slice_bits",
    "تسركيت_أنواع_بايتات_كومون_بايتات_ميكسين_فروم_بيتس": "tsrkit_types.bytes_common.BytesMixin.from_bits",
    "تسركيت_أنواع_بايتات_كومون_بايتات_ميكسين_فروم_جسون": "tsrkit_types.bytes_common.BytesMixin.from_json",
    "تسركيت_أنواع_بايتات_كومون_فاليدات_بيت_وردير": "tsrkit_types.bytes_common.validate_bit_order",
    "تسركيت_أنواع_بيتس_بيتس": "tsrkit_types.bits.Bits",
    "تسركيت_أنواع_بيتس_بيتس_إلى_جسون": "tsrkit_types.bits.Bits.to_json",
    "تسركيت_أنواع_بيتس_بيتس_ديكود_فروم": "tsrkit_types.bits.Bits.decode_from",
    "تسركيت_أنواع_بيتس_بيتس_فروم_جسون": "tsrkit_types.bits.Bits.from_json",
    "تسركيت_أنواع_بيتس_بيتس_ينكود_حجم": "tsrkit_types.bits.Bits.encode_size",
    "تسركيت_أنواع_بيتس_بيتس_ينكود_ينتو": "tsrkit_types.bits.Bits.encode_into",
    "تسركيت_أنواع_بيتيري_بيت_اري": "tsrkit_types.bytearray.ByteArray",
    "تسركيت_أنواع_بيتيري_بيت_اري_ديكود_فروم": "tsrkit_types.bytearray.ByteArray.decode_from",
    "تسركيت_أنواع_بيتيري_بيت_اري_ينكود_حجم": "tsrkit_types.bytearray.ByteArray.encode_size",
    "تسركيت_أنواع_بيتيري_بيت_اري_ينكود_ينتو": "tsrkit_types.bytearray.ByteArray.encode_into",
    "تسركيت_أنواع_تشويك_تشويك": "tsrkit_types.choice.Choice",
    "تسركيت_أنواع_تشويك_تشويك_إلى_جسون": "tsrkit_types.choice.Choice.to_json",
    "تسركيت_أنواع_تشويك_تشويك_جلب_مفتاح": "tsrkit_types.choice.Choice.get_key",
    "تسركيت_أنواع_تشويك_تشويك_ديكود_فروم": "tsrkit_types.choice.Choice.decode_from",
    "تسركيت_أنواع_تشويك_تشويك_ضبط": "tsrkit_types.choice.Choice.set",
    "تسركيت_أنواع_تشويك_تشويك_فروم_جسون": "tsrkit_types.choice.Choice.from_json",
    "تسركيت_أنواع_تشويك_تشويك_ونوراب": "tsrkit_types.choice.Choice.unwrap",
    "تسركيت_أنواع_تشويك_تشويك_ينكود_حجم": "tsrkit_types.choice.Choice.encode_size",
    "تسركيت_أنواع_تشويك_تشويك_ينكود_ينتو": "tsrkit_types.choice.Choice.encode_into",
    "تسركيت_أنواع_خيار_خيار": "tsrkit_types.option.Option",
    "تسركيت_أنواع_خيار_خيار_إلى_جسون": "tsrkit_types.option.Option.to_json",
    "تسركيت_أنواع_خيار_خيار_ضبط": "tsrkit_types.option.Option.set",
    "تسركيت_أنواع_خيار_خيار_فروم_جسون": "tsrkit_types.option.Option.from_json",
    "تسركيت_أنواع_ديكتيوناري_ديكتيوناري": "tsrkit_types.dictionary.Dictionary",
    "تسركيت_أنواع_ديكتيوناري_ديكتيوناري_إلى_جسون": "tsrkit_types.dictionary.Dictionary.to_json",
    "تسركيت_أنواع_ديكتيوناري_ديكتيوناري_حدّث": "tsrkit_types.dictionary.Dictionary.update",
    "تسركيت_أنواع_ديكتيوناري_ديكتيوناري_ديكود_فروم": "tsrkit_types.dictionary.Dictionary.decode_from",
    "تسركيت_أنواع_ديكتيوناري_ديكتيوناري_فروم_جسون": "tsrkit_types.dictionary.Dictionary.from_json",
    "تسركيت_أنواع_ديكتيوناري_ديكتيوناري_ينكود_حجم": "tsrkit_types.dictionary.Dictionary.encode_size",
    "تسركيت_أنواع_ديكتيوناري_ديكتيوناري_ينكود_ينتو": "tsrkit_types.dictionary.Dictionary.encode_into",
    "تسركيت_أنواع_ديكتيوناري_قاموس_تشيك_ميتا": "tsrkit_types.dictionary.DictCheckMeta",
    "تسركيت_أنواع_سيكوينسيس_اري": "tsrkit_types.sequences.Array",
    "تسركيت_أنواع_سيكوينسيس_باونديد_فيكتور": "tsrkit_types.sequences.BoundedVector",
    "تسركيت_أنواع_سيكوينسيس_تسلسل": "tsrkit_types.sequences.Seq",
    "تسركيت_أنواع_سيكوينسيس_تسلسل_أدرج": "tsrkit_types.sequences.Seq.insert",
    "تسركيت_أنواع_سيكوينسيس_تسلسل_ألحق": "tsrkit_types.sequences.Seq.append",
    "تسركيت_أنواع_سيكوينسيس_تسلسل_إلى_جسون": "tsrkit_types.sequences.Seq.to_json",
    "تسركيت_أنواع_سيكوينسيس_تسلسل_تشيك_ميتا": "tsrkit_types.sequences.SeqCheckMeta",
    "تسركيت_أنواع_سيكوينسيس_تسلسل_ديكود_فروم": "tsrkit_types.sequences.Seq.decode_from",
    "تسركيت_أنواع_سيكوينسيس_تسلسل_فروم_جسون": "tsrkit_types.sequences.Seq.from_json",
    "تسركيت_أنواع_سيكوينسيس_تسلسل_مدّد": "tsrkit_types.sequences.Seq.extend",
    "تسركيت_أنواع_سيكوينسيس_تسلسل_ينكود_حجم": "tsrkit_types.sequences.Seq.encode_size",
    "تسركيت_أنواع_سيكوينسيس_تسلسل_ينكود_ينتو": "tsrkit_types.sequences.Seq.encode_into",
    "تسركيت_أنواع_سيكوينسيس_تيبيد_اري": "tsrkit_types.sequences.TypedArray",
    "تسركيت_أنواع_سيكوينسيس_تيبيد_باونديد_فيكتور": "tsrkit_types.sequences.TypedBoundedVector",
    "تسركيت_أنواع_سيكوينسيس_تيبيد_فيكتور": "tsrkit_types.sequences.TypedVector",
    "تسركيت_أنواع_سيكوينسيس_فيكتور": "tsrkit_types.sequences.Vector",
    "تسركيت_أنواع_منطقي_منطقي": "tsrkit_types.bool.Bool",
    "تسركيت_أنواع_منطقي_منطقي_إلى_جسون": "tsrkit_types.bool.Bool.to_json",
    "تسركيت_أنواع_منطقي_منطقي_ديكود_فروم": "tsrkit_types.bool.Bool.decode_from",
    "تسركيت_أنواع_منطقي_منطقي_فروم_جسون": "tsrkit_types.bool.Bool.from_json",
    "تسركيت_أنواع_منطقي_منطقي_ينكود_حجم": "tsrkit_types.bool.Bool.encode_size",
    "تسركيت_أنواع_منطقي_منطقي_ينكود_ينتو": "tsrkit_types.bool.Bool.encode_into",
    "تسركيت_أنواع_نص_نص": "tsrkit_types.string.String",
    "تسركيت_أنواع_نص_نص_إلى_جسون": "tsrkit_types.string.String.to_json",
    "تسركيت_أنواع_نص_نص_ديكود": "tsrkit_types.string.String.decode",
    "تسركيت_أنواع_نص_نص_ديكود_فروم": "tsrkit_types.string.String.decode_from",
    "تسركيت_أنواع_نص_نص_فروم_جسون": "tsrkit_types.string.String.from_json",
    "تسركيت_أنواع_نص_نص_ينكود": "tsrkit_types.string.String.encode",
    "تسركيت_أنواع_نص_نص_ينكود_حجم": "tsrkit_types.string.String.encode_size",
    "تسركيت_أنواع_نص_نص_ينكود_ينتو": "tsrkit_types.string.String.encode_into",
    "تسركيت_أنواع_نول_نول_نوع": "tsrkit_types.null.NullType",
    "تسركيت_أنواع_نول_نول_نوع_إلى_جسون": "tsrkit_types.null.NullType.to_json",
    "تسركيت_أنواع_نول_نول_نوع_ديكود_فروم": "tsrkit_types.null.NullType.decode_from",
    "تسركيت_أنواع_نول_نول_نوع_فروم_جسون": "tsrkit_types.null.NullType.from_json",
    "تسركيت_أنواع_نول_نول_نوع_ينكود_حجم": "tsrkit_types.null.NullType.encode_size",
    "تسركيت_أنواع_نول_نول_نوع_ينكود_ينتو": "tsrkit_types.null.NullType.encode_into",
    "تسركيت_أنواع_ينتيجيرس_صحيح": "tsrkit_types.integers.Int",
    "تسركيت_أنواع_ينتيجيرس_صحيح_إلى_بيتس": "tsrkit_types.integers.Int.to_bits",
    "تسركيت_أنواع_ينتيجيرس_صحيح_إلى_جسون": "tsrkit_types.integers.Int.to_json",
    "تسركيت_أنواع_ينتيجيرس_صحيح_إلى_ونسيجنيد": "tsrkit_types.integers.Int.to_unsigned",
    "تسركيت_أنواع_ينتيجيرس_صحيح_تشيك_ميتا": "tsrkit_types.integers.IntCheckMeta",
    "تسركيت_أنواع_ينتيجيرس_صحيح_ديكود_فروم": "tsrkit_types.integers.Int.decode_from",
    "تسركيت_أنواع_ينتيجيرس_صحيح_فروم_بيتس": "tsrkit_types.integers.Int.from_bits",
    "تسركيت_أنواع_ينتيجيرس_صحيح_فروم_جسون": "tsrkit_types.integers.Int.from_json",
    "تسركيت_أنواع_ينتيجيرس_صحيح_ل": "tsrkit_types.integers.Int.l",
    "تسركيت_أنواع_ينتيجيرس_صحيح_ينكود_حجم": "tsrkit_types.integers.Int.encode_size",
    "تسركيت_أنواع_ينتيجيرس_صحيح_ينكود_ينتو": "tsrkit_types.integers.Int.encode_into",
    "تسركيت_أنواع_ينوم_ينوم": "tsrkit_types.enum.Enum",
    "تسركيت_أنواع_ينوم_ينوم_إلى_جسون": "tsrkit_types.enum.Enum.to_json",
    "تسركيت_أنواع_ينوم_ينوم_ديكود": "tsrkit_types.enum.Enum.decode",
    "تسركيت_أنواع_ينوم_ينوم_ديكود_فروم": "tsrkit_types.enum.Enum.decode_from",
    "تسركيت_أنواع_ينوم_ينوم_فروم_جسون": "tsrkit_types.enum.Enum.from_json",
    "تسركيت_أنواع_ينوم_ينوم_ينكود": "tsrkit_types.enum.Enum.encode",
    "تسركيت_أنواع_ينوم_ينوم_ينكود_حجم": "tsrkit_types.enum.Enum.encode_size",
    "تسركيت_أنواع_ينوم_ينوم_ينكود_ينتو": "tsrkit_types.enum.Enum.encode_into",
}

TSRKIT_TYPES_CONSTS = {
    "تسركيت_أنواع_كونستانتس_MAX_BITS_طول": "tsrkit_types.constants.MAX_BITS_LENGTH",
    "تسركيت_أنواع_كونستانتس_MAX_بيتيري_SIZE": "tsrkit_types.constants.MAX_BYTEARRAY_SIZE",
    "تسركيت_أنواع_كونستانتس_MAX_تسلسل_طول": "tsrkit_types.constants.MAX_SEQUENCE_LENGTH",
    "تسركيت_أنواع_كونستانتس_MAX_ديكتيوناري_SIZE": "tsrkit_types.constants.MAX_DICTIONARY_SIZE",
    "تسركيت_أنواع_كونستانتس_MAX_نص_BYTES": "tsrkit_types.constants.MAX_STRING_BYTES",
    "تسركيت_أنواع_كونستانتس_MAX_نيستينج_DEPTH": "tsrkit_types.constants.MAX_NESTING_DEPTH",
}

IMPORT_MODULES = ['tsrkit_types', 'tsrkit_types.bits', 'tsrkit_types.bool', 'tsrkit_types.bytearray', 'tsrkit_types.bytes', 'tsrkit_types.bytes_common', 'tsrkit_types.choice', 'tsrkit_types.constants', 'tsrkit_types.dictionary', 'tsrkit_types.enum', 'tsrkit_types.integers', 'tsrkit_types.null', 'tsrkit_types.option', 'tsrkit_types.sequences', 'tsrkit_types.string', 'tsrkit_types.struct']
IMPORT_CHECK = r"(?<![\w.])(?:tsrkit_types)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TSRKIT_TYPES_HELP = [
    "# tsrkit_types - مكتبة tsrkit_types للغة APL",
]

_TSRKIT_TYPES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tsrkit_types_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TSRKIT_TYPES_CONSTS:
        return TSRKIT_TYPES_CONSTS[word]
    if word in TSRKIT_TYPES_FUNCS:
        return TSRKIT_TYPES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TSRKIT_TYPES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TSRKIT_TYPES_TOKEN.sub(_tsrkit_types_replace, text)
