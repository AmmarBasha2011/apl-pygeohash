Last updated: 2026-12-04

# مكتبة pygeohash للغة APL

مكتبة pygeohash للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pygeohash`.

## التثبيت

```
عمار مكتبة تحميل pygeohash
```

أو من داخل مشروعك:

```apl
استورد pygeohash
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pygeohash`، فلازم تكون متسطبة:

```
pip install pygeohash
```

## الكلمات اللي بتضيفها

**70 عنصراً عربياً** (الدوال: 59، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيجيوهاش_أنواع_اسيرت_فاليد_جيوهاش` | `pygeohash.types.assert_valid_geohash` | دالة |
| `بيجيوهاش_أنواع_اسيرت_فاليد_لاتيتود` | `pygeohash.types.assert_valid_latitude` | دالة |
| `بيجيوهاش_أنواع_اسيرت_فاليد_لونجيتود` | `pygeohash.types.assert_valid_longitude` | دالة |
| `بيجيوهاش_أنواع_هل_جيوهاش_داتافرام` | `pygeohash.types.is_geohash_dataframe` | دالة |
| `بيجيوهاش_أنواع_هل_جيوهاش_سيريس` | `pygeohash.types.is_geohash_series` | دالة |
| `بيجيوهاش_أنواع_هل_فاليد_جيوهاش` | `pygeohash.types.is_valid_geohash` | دالة |
| `بيجيوهاش_أنواع_هل_فاليد_لاتيتود` | `pygeohash.types.is_valid_latitude` | دالة |
| `بيجيوهاش_أنواع_هل_فاليد_لونجيتود` | `pygeohash.types.is_valid_longitude` | دالة |
| `بيجيوهاش_أنواع_هل_لاتيتود_سيريس` | `pygeohash.types.is_latitude_series` | دالة |
| `بيجيوهاش_أنواع_هل_لونجيتود_سيريس` | `pygeohash.types.is_longitude_series` | دالة |
| `بيجيوهاش_إحصاءات_ساوثيرن` | `pygeohash.stats.southern` | دالة |
| `بيجيوهاش_إحصاءات_ستد` | `pygeohash.stats.std` | دالة |
| `بيجيوهاش_إحصاءات_فاريانك` | `pygeohash.stats.variance` | دالة |
| `بيجيوهاش_إحصاءات_متوسط` | `pygeohash.stats.mean` | دالة |
| `بيجيوهاش_إحصاءات_نورثيرن` | `pygeohash.stats.northern` | دالة |
| `بيجيوهاش_إحصاءات_ويستيرن` | `pygeohash.stats.western` | دالة |
| `بيجيوهاش_إحصاءات_يستيرن` | `pygeohash.stats.eastern` | دالة |
| `بيجيوهاش_باوندينج_بوكس_باوندينج_بوكس` | `pygeohash.bounding_box.BoundingBox` | دالة |
| `بيجيوهاش_باوندينج_بوكس_جلب_باوندينج_بوكس` | `pygeohash.bounding_box.get_bounding_box` | دالة |
| `بيجيوهاش_باوندينج_بوكس_جيوهاشيس_ين_بوكس` | `pygeohash.bounding_box.geohashes_in_box` | دالة |
| `بيجيوهاش_باوندينج_بوكس_جيوهاشيس_ين_راديوس` | `pygeohash.bounding_box.geohashes_in_radius` | دالة |
| `بيجيوهاش_باوندينج_بوكس_دو_بوكسيس_ينتيرسيكت` | `pygeohash.bounding_box.do_boxes_intersect` | دالة |
| `بيجيوهاش_باوندينج_بوكس_هل_بوينت_ين_بوكس` | `pygeohash.bounding_box.is_point_in_box` | دالة |
| `بيجيوهاش_باوندينج_بوكس_هل_بوينت_ين_جيوهاش` | `pygeohash.bounding_box.is_point_in_geohash` | دالة |
| `بيجيوهاش_تسجيل_أضف_تدفق_هاندلير` | `pygeohash.logging.add_stream_handler` | دالة |
| `بيجيوهاش_تسجيل_أضف_ملف_هاندلير` | `pygeohash.logging.add_file_handler` | دالة |
| `بيجيوهاش_تسجيل_احذف_كل_هاندليرس` | `pygeohash.logging.remove_all_handlers` | دالة |
| `بيجيوهاش_تسجيل_جلب_لوجير` | `pygeohash.logging.get_logger` | دالة |
| `بيجيوهاش_تسجيل_ضبط_سجل_ليفيل` | `pygeohash.logging.set_log_level` | دالة |
| `بيجيوهاش_جيوهاش_أنواع_لات_لونج` | `pygeohash.geohash_types.LatLong` | دالة |
| `بيجيوهاش_جيوهاش_أنواع_يكساكت_لات_لونج` | `pygeohash.geohash_types.ExactLatLong` | دالة |
| `بيجيوهاش_جيوهاش_ديكود` | `pygeohash.geohash.decode` | دالة |
| `بيجيوهاش_جيوهاش_ديكود_بالضبط` | `pygeohash.geohash.decode_exactly` | دالة |
| `بيجيوهاش_جيوهاش_ديكود_كثير` | `pygeohash.geohash.decode_many` | دالة |
| `بيجيوهاش_جيوهاش_ينكود` | `pygeohash.geohash.encode` | دالة |
| `بيجيوهاش_جيوهاش_ينكود_ستريكتلي` | `pygeohash.geohash.encode_strictly` | دالة |
| `بيجيوهاش_جيوهاش_ينكود_كثير` | `pygeohash.geohash.encode_many` | دالة |
| `بيجيوهاش_ديستانسيس_جيوهاش_ابروكسيمات_ديستانك` | `pygeohash.distances.geohash_approximate_distance` | دالة |
| `بيجيوهاش_ديستانسيس_جيوهاش_هافيرسين_ديستانك` | `pygeohash.distances.geohash_haversine_distance` | دالة |
| `بيجيوهاش_فيز_أضف_جيوهاش` | `pygeohash.viz.add_geohash` | دالة |
| `بيجيوهاش_فيز_أضف_جيوهاش_جريد` | `pygeohash.viz.add_geohash_grid` | دالة |
| `بيجيوهاش_فيز_أضف_جيوهاشيس` | `pygeohash.viz.add_geohashes` | دالة |
| `بيجيوهاش_فيز_بلوت_جيوهاش` | `pygeohash.viz.plot_geohash` | دالة |
| `بيجيوهاش_فيز_بلوت_جيوهاشيس` | `pygeohash.viz.plot_geohashes` | دالة |
| `بيجيوهاش_فيز_فوليوم_طبّق` | `pygeohash.viz.folium_map` | دالة |
| `بيجيوهاش_فيز_فوليوم_طبّق_بروتوكول` | `pygeohash.viz.FoliumMapProtocol` | دالة |
| `بيجيوهاش_فيز_فوليوم_طبّق_بروتوكول_أضف_تشيلد` | `pygeohash.viz.FoliumMapProtocol.add_child` | دالة |
| `بيجيوهاش_فيز_فوليوم_طبّق_بروتوكول_أضف_جيوهاش` | `pygeohash.viz.FoliumMapProtocol.add_geohash` | دالة |
| `بيجيوهاش_فيز_فوليوم_طبّق_بروتوكول_أضف_جيوهاش_جريد` | `pygeohash.viz.FoliumMapProtocol.add_geohash_grid` | دالة |
| `بيجيوهاش_فيز_فوليوم_طبّق_بروتوكول_أضف_جيوهاشيس` | `pygeohash.viz.FoliumMapProtocol.add_geohashes` | دالة |
| `بيجيوهاش_نيغبور_جلب_ادجاسينت` | `pygeohash.neighbor.get_adjacent` | دالة |
| `بيجيوهاش_نيغبور_جلب_نيغبورس` | `pygeohash.neighbor.get_neighbors` | دالة |
| `بيجيوهاش_ينتيروب_تيل` | `pygeohash.interop.Tile` | دالة |
| `بيجيوهاش_ينتيروب_تيل_إلى_جيوهاش` | `pygeohash.interop.tile_to_geohash` | دالة |
| `بيجيوهاش_ينتيروب_جيوهاش_إلى_تيل` | `pygeohash.interop.geohash_to_tile` | دالة |
| `بيجيوهاش_ينتيروب_جيوهاش_إلى_صحيح` | `pygeohash.interop.geohash_to_int` | دالة |
| `بيجيوهاش_ينتيروب_جيوهاش_إلى_كوادكي` | `pygeohash.interop.geohash_to_quadkey` | دالة |
| `بيجيوهاش_ينتيروب_جيوهاش_فروم_صحيح` | `pygeohash.interop.geohash_from_int` | دالة |
| `بيجيوهاش_ينتيروب_كوادكي_إلى_جيوهاش` | `pygeohash.interop.quadkey_to_geohash` | دالة |
| `بيجيوهاش_TYPE_تشيكينج` | `pygeohash.TYPE_CHECKING` | ثابت |
| `بيجيوهاش_أنواع_EARTH_راديوس` | `pygeohash.types.EARTH_RADIUS` | ثابت |
| `بيجيوهاش_أنواع_TYPE_تشيكينج` | `pygeohash.types.TYPE_CHECKING` | ثابت |
| `بيجيوهاش_باوندينج_بوكس_افتراضي_MAX_CELLS` | `pygeohash.bounding_box.DEFAULT_MAX_CELLS` | ثابت |
| `بيجيوهاش_جيوهاش_MAX_بريسيسيون` | `pygeohash.geohash.MAX_PRECISION` | ثابت |
| `بيجيوهاش_جيوهاش_MIN_بريسيسيون` | `pygeohash.geohash.MIN_PRECISION` | ثابت |
| `بيجيوهاش_ينتيروب_MAX_ZOOM` | `pygeohash.interop.MAX_ZOOM` | ثابت |
| `بيجيوهاش_ينتيروب_MAX_بريسيسيون` | `pygeohash.interop.MAX_PRECISION` | ثابت |
| `بيجيوهاش_ينتيروب_MIN_ZOOM` | `pygeohash.interop.MIN_ZOOM` | ثابت |
| `بيجيوهاش_ينتيروب_MIN_بريسيسيون` | `pygeohash.interop.MIN_PRECISION` | ثابت |
| `بيجيوهاش_ينتيروب_WEB_ميركاتور_LAT_LIMIT` | `pygeohash.interop.WEB_MERCATOR_LAT_LIMIT` | ثابت |
