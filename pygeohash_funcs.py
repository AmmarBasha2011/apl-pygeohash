"""مولّد تلقائياً — مكتبة pygeohash لـ APL.

مكتبة pygeohash — مكتبة pygeohash للغة APL للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pygeohash، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYGEOHASH_FUNCS = {
    "بيجيوهاش_أنواع_اسيرت_فاليد_جيوهاش": "pygeohash.types.assert_valid_geohash",
    "بيجيوهاش_أنواع_اسيرت_فاليد_لاتيتود": "pygeohash.types.assert_valid_latitude",
    "بيجيوهاش_أنواع_اسيرت_فاليد_لونجيتود": "pygeohash.types.assert_valid_longitude",
    "بيجيوهاش_أنواع_هل_جيوهاش_داتافرام": "pygeohash.types.is_geohash_dataframe",
    "بيجيوهاش_أنواع_هل_جيوهاش_سيريس": "pygeohash.types.is_geohash_series",
    "بيجيوهاش_أنواع_هل_فاليد_جيوهاش": "pygeohash.types.is_valid_geohash",
    "بيجيوهاش_أنواع_هل_فاليد_لاتيتود": "pygeohash.types.is_valid_latitude",
    "بيجيوهاش_أنواع_هل_فاليد_لونجيتود": "pygeohash.types.is_valid_longitude",
    "بيجيوهاش_أنواع_هل_لاتيتود_سيريس": "pygeohash.types.is_latitude_series",
    "بيجيوهاش_أنواع_هل_لونجيتود_سيريس": "pygeohash.types.is_longitude_series",
    "بيجيوهاش_إحصاءات_ساوثيرن": "pygeohash.stats.southern",
    "بيجيوهاش_إحصاءات_ستد": "pygeohash.stats.std",
    "بيجيوهاش_إحصاءات_فاريانك": "pygeohash.stats.variance",
    "بيجيوهاش_إحصاءات_متوسط": "pygeohash.stats.mean",
    "بيجيوهاش_إحصاءات_نورثيرن": "pygeohash.stats.northern",
    "بيجيوهاش_إحصاءات_ويستيرن": "pygeohash.stats.western",
    "بيجيوهاش_إحصاءات_يستيرن": "pygeohash.stats.eastern",
    "بيجيوهاش_باوندينج_بوكس_باوندينج_بوكس": "pygeohash.bounding_box.BoundingBox",
    "بيجيوهاش_باوندينج_بوكس_جلب_باوندينج_بوكس": "pygeohash.bounding_box.get_bounding_box",
    "بيجيوهاش_باوندينج_بوكس_جيوهاشيس_ين_بوكس": "pygeohash.bounding_box.geohashes_in_box",
    "بيجيوهاش_باوندينج_بوكس_جيوهاشيس_ين_راديوس": "pygeohash.bounding_box.geohashes_in_radius",
    "بيجيوهاش_باوندينج_بوكس_دو_بوكسيس_ينتيرسيكت": "pygeohash.bounding_box.do_boxes_intersect",
    "بيجيوهاش_باوندينج_بوكس_هل_بوينت_ين_بوكس": "pygeohash.bounding_box.is_point_in_box",
    "بيجيوهاش_باوندينج_بوكس_هل_بوينت_ين_جيوهاش": "pygeohash.bounding_box.is_point_in_geohash",
    "بيجيوهاش_تسجيل_أضف_تدفق_هاندلير": "pygeohash.logging.add_stream_handler",
    "بيجيوهاش_تسجيل_أضف_ملف_هاندلير": "pygeohash.logging.add_file_handler",
    "بيجيوهاش_تسجيل_احذف_كل_هاندليرس": "pygeohash.logging.remove_all_handlers",
    "بيجيوهاش_تسجيل_جلب_لوجير": "pygeohash.logging.get_logger",
    "بيجيوهاش_تسجيل_ضبط_سجل_ليفيل": "pygeohash.logging.set_log_level",
    "بيجيوهاش_جيوهاش_أنواع_لات_لونج": "pygeohash.geohash_types.LatLong",
    "بيجيوهاش_جيوهاش_أنواع_يكساكت_لات_لونج": "pygeohash.geohash_types.ExactLatLong",
    "بيجيوهاش_جيوهاش_ديكود": "pygeohash.geohash.decode",
    "بيجيوهاش_جيوهاش_ديكود_بالضبط": "pygeohash.geohash.decode_exactly",
    "بيجيوهاش_جيوهاش_ديكود_كثير": "pygeohash.geohash.decode_many",
    "بيجيوهاش_جيوهاش_ينكود": "pygeohash.geohash.encode",
    "بيجيوهاش_جيوهاش_ينكود_ستريكتلي": "pygeohash.geohash.encode_strictly",
    "بيجيوهاش_جيوهاش_ينكود_كثير": "pygeohash.geohash.encode_many",
    "بيجيوهاش_ديستانسيس_جيوهاش_ابروكسيمات_ديستانك": "pygeohash.distances.geohash_approximate_distance",
    "بيجيوهاش_ديستانسيس_جيوهاش_هافيرسين_ديستانك": "pygeohash.distances.geohash_haversine_distance",
    "بيجيوهاش_فيز_أضف_جيوهاش": "pygeohash.viz.add_geohash",
    "بيجيوهاش_فيز_أضف_جيوهاش_جريد": "pygeohash.viz.add_geohash_grid",
    "بيجيوهاش_فيز_أضف_جيوهاشيس": "pygeohash.viz.add_geohashes",
    "بيجيوهاش_فيز_بلوت_جيوهاش": "pygeohash.viz.plot_geohash",
    "بيجيوهاش_فيز_بلوت_جيوهاشيس": "pygeohash.viz.plot_geohashes",
    "بيجيوهاش_فيز_فوليوم_طبّق": "pygeohash.viz.folium_map",
    "بيجيوهاش_فيز_فوليوم_طبّق_بروتوكول": "pygeohash.viz.FoliumMapProtocol",
    "بيجيوهاش_فيز_فوليوم_طبّق_بروتوكول_أضف_تشيلد": "pygeohash.viz.FoliumMapProtocol.add_child",
    "بيجيوهاش_فيز_فوليوم_طبّق_بروتوكول_أضف_جيوهاش": "pygeohash.viz.FoliumMapProtocol.add_geohash",
    "بيجيوهاش_فيز_فوليوم_طبّق_بروتوكول_أضف_جيوهاش_جريد": "pygeohash.viz.FoliumMapProtocol.add_geohash_grid",
    "بيجيوهاش_فيز_فوليوم_طبّق_بروتوكول_أضف_جيوهاشيس": "pygeohash.viz.FoliumMapProtocol.add_geohashes",
    "بيجيوهاش_نيغبور_جلب_ادجاسينت": "pygeohash.neighbor.get_adjacent",
    "بيجيوهاش_نيغبور_جلب_نيغبورس": "pygeohash.neighbor.get_neighbors",
    "بيجيوهاش_ينتيروب_تيل": "pygeohash.interop.Tile",
    "بيجيوهاش_ينتيروب_تيل_إلى_جيوهاش": "pygeohash.interop.tile_to_geohash",
    "بيجيوهاش_ينتيروب_جيوهاش_إلى_تيل": "pygeohash.interop.geohash_to_tile",
    "بيجيوهاش_ينتيروب_جيوهاش_إلى_صحيح": "pygeohash.interop.geohash_to_int",
    "بيجيوهاش_ينتيروب_جيوهاش_إلى_كوادكي": "pygeohash.interop.geohash_to_quadkey",
    "بيجيوهاش_ينتيروب_جيوهاش_فروم_صحيح": "pygeohash.interop.geohash_from_int",
    "بيجيوهاش_ينتيروب_كوادكي_إلى_جيوهاش": "pygeohash.interop.quadkey_to_geohash",
}

PYGEOHASH_CONSTS = {
    "بيجيوهاش_TYPE_تشيكينج": "pygeohash.TYPE_CHECKING",
    "بيجيوهاش_أنواع_EARTH_راديوس": "pygeohash.types.EARTH_RADIUS",
    "بيجيوهاش_أنواع_TYPE_تشيكينج": "pygeohash.types.TYPE_CHECKING",
    "بيجيوهاش_باوندينج_بوكس_افتراضي_MAX_CELLS": "pygeohash.bounding_box.DEFAULT_MAX_CELLS",
    "بيجيوهاش_جيوهاش_MAX_بريسيسيون": "pygeohash.geohash.MAX_PRECISION",
    "بيجيوهاش_جيوهاش_MIN_بريسيسيون": "pygeohash.geohash.MIN_PRECISION",
    "بيجيوهاش_ينتيروب_MAX_ZOOM": "pygeohash.interop.MAX_ZOOM",
    "بيجيوهاش_ينتيروب_MAX_بريسيسيون": "pygeohash.interop.MAX_PRECISION",
    "بيجيوهاش_ينتيروب_MIN_ZOOM": "pygeohash.interop.MIN_ZOOM",
    "بيجيوهاش_ينتيروب_MIN_بريسيسيون": "pygeohash.interop.MIN_PRECISION",
    "بيجيوهاش_ينتيروب_WEB_ميركاتور_LAT_LIMIT": "pygeohash.interop.WEB_MERCATOR_LAT_LIMIT",
}

IMPORT_MODULES = ['pygeohash', 'pygeohash.bounding_box', 'pygeohash.distances', 'pygeohash.geohash', 'pygeohash.geohash_types', 'pygeohash.interop', 'pygeohash.logging', 'pygeohash.neighbor', 'pygeohash.stats', 'pygeohash.types', 'pygeohash.viz']
IMPORT_CHECK = r"(?<![\w.])(?:pygeohash)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYGEOHASH_HELP = [
    "# pygeohash - مكتبة pygeohash — مكتبة pygeohash للغة APL للغة APL",
]

_PYGEOHASH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pygeohash_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYGEOHASH_CONSTS:
        return PYGEOHASH_CONSTS[word]
    if word in PYGEOHASH_FUNCS:
        return PYGEOHASH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYGEOHASH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYGEOHASH_TOKEN.sub(_pygeohash_replace, text)
