"""مولّد تلقائياً — مكتبة langchain_redis لـ APL.

مكتبة langchain_redis للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langchain_redis، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGCHAIN_REDIS_FUNCS = {
    "لانجتشين_ريديس_إعداد_ريديس_إعداد": "langchain_redis.config.RedisConfig",
    "لانجتشين_ريديس_إعداد_ريديس_إعداد_إلى_فهرس_ستشيما": "langchain_redis.config.RedisConfig.to_index_schema",
    "لانجتشين_ريديس_إعداد_ريديس_إعداد_تشيك_ستشيما_خيارات": "langchain_redis.config.RedisConfig.check_schema_options",
    "لانجتشين_ريديس_إعداد_ريديس_إعداد_تشيك_فيكتور_اترس": "langchain_redis.config.RedisConfig.check_vector_attrs",
    "لانجتشين_ريديس_إعداد_ريديس_إعداد_ريديس": "langchain_redis.config.RedisConfig.redis",
    "لانجتشين_ريديس_إعداد_ريديس_إعداد_ضبط_مفتاح_بريفيكس": "langchain_redis.config.RedisConfig.set_key_prefix",
    "لانجتشين_ريديس_إعداد_ريديس_إعداد_فروم_ستشيما": "langchain_redis.config.RedisConfig.from_schema",
    "لانجتشين_ريديس_إعداد_ريديس_إعداد_فروم_كوارجس": "langchain_redis.config.RedisConfig.from_kwargs",
    "لانجتشين_ريديس_إعداد_ريديس_إعداد_فروم_يامل": "langchain_redis.config.RedisConfig.from_yaml",
    "لانجتشين_ريديس_إعداد_ريديس_إعداد_فروم_يكسيستينج_فهرس": "langchain_redis.config.RedisConfig.from_existing_index",
    "لانجتشين_ريديس_إعداد_ريديس_إعداد_هل_سينتينيل_ورل": "langchain_redis.config.RedisConfig.is_sentinel_url",
    "لانجتشين_ريديس_إعداد_ريديس_إعداد_ويث_ميتاداتا_ستشيما": "langchain_redis.config.RedisConfig.with_metadata_schema",
    "لانجتشين_ريديس_تشات_ميساج_هيستوري_ريديس_تشات_ميساج_هيستوري": "langchain_redis.chat_message_history.RedisChatMessageHistory",
    "لانجتشين_ريديس_تشات_ميساج_هيستوري_ريديس_تشات_ميساج_هيستوري_أضف_ميساج": "langchain_redis.chat_message_history.RedisChatMessageHistory.add_message",
    "لانجتشين_ريديس_تشات_ميساج_هيستوري_ريديس_تشات_ميساج_هيستوري_أضف_ميساجيس": "langchain_redis.chat_message_history.RedisChatMessageHistory.add_messages",
    "لانجتشين_ريديس_تشات_ميساج_هيستوري_ريديس_تشات_ميساج_هيستوري_احذف": "langchain_redis.chat_message_history.RedisChatMessageHistory.delete",
    "لانجتشين_ريديس_تشات_ميساج_هيستوري_ريديس_تشات_ميساج_هيستوري_امسح": "langchain_redis.chat_message_history.RedisChatMessageHistory.clear",
    "لانجتشين_ريديس_تشات_ميساج_هيستوري_ريديس_تشات_ميساج_هيستوري_سيرتش_ميساجيس": "langchain_redis.chat_message_history.RedisChatMessageHistory.search_messages",
    "لانجتشين_ريديس_ذاكرة_مؤقتة_ريديس_ذاكرة_مؤقتة": "langchain_redis.cache.RedisCache",
    "لانجتشين_ريديس_ذاكرة_مؤقتة_ريديس_ذاكرة_مؤقتة_امسح": "langchain_redis.cache.RedisCache.clear",
    "لانجتشين_ريديس_ذاكرة_مؤقتة_ريديس_ذاكرة_مؤقتة_حدّث": "langchain_redis.cache.RedisCache.update",
    "لانجتشين_ريديس_ذاكرة_مؤقتة_ريديس_ذاكرة_مؤقتة_لوكوب": "langchain_redis.cache.RedisCache.lookup",
    "لانجتشين_ريديس_ذاكرة_مؤقتة_ريديس_سيمانتيك_ذاكرة_مؤقتة": "langchain_redis.cache.RedisSemanticCache",
    "لانجتشين_ريديس_ذاكرة_مؤقتة_ريديس_سيمانتيك_ذاكرة_مؤقتة_اسم": "langchain_redis.cache.RedisSemanticCache.name",
    "لانجتشين_ريديس_ذاكرة_مؤقتة_ريديس_سيمانتيك_ذاكرة_مؤقتة_اكلير": "langchain_redis.cache.RedisSemanticCache.aclear",
    "لانجتشين_ريديس_ذاكرة_مؤقتة_ريديس_سيمانتيك_ذاكرة_مؤقتة_الوكوب": "langchain_redis.cache.RedisSemanticCache.alookup",
    "لانجتشين_ريديس_ذاكرة_مؤقتة_ريديس_سيمانتيك_ذاكرة_مؤقتة_امسح": "langchain_redis.cache.RedisSemanticCache.clear",
    "لانجتشين_ريديس_ذاكرة_مؤقتة_ريديس_سيمانتيك_ذاكرة_مؤقتة_اوبدات": "langchain_redis.cache.RedisSemanticCache.aupdate",
    "لانجتشين_ريديس_ذاكرة_مؤقتة_ريديس_سيمانتيك_ذاكرة_مؤقتة_حدّث": "langchain_redis.cache.RedisSemanticCache.update",
    "لانجتشين_ريديس_ذاكرة_مؤقتة_ريديس_سيمانتيك_ذاكرة_مؤقتة_لوكوب": "langchain_redis.cache.RedisSemanticCache.lookup",
    "لانجتشين_ريديس_ذاكرة_مؤقتة_ريديس_سيمانتيك_ذاكرة_مؤقتة_ميجرات_فهرس": "langchain_redis.cache.RedisSemanticCache.migrate_index",
    "لانجتشين_ريديس_ذاكرة_مؤقتة_لانج_ذاكرة_مؤقتة_سيمانتيك_ذاكرة_مؤقتة": "langchain_redis.cache.LangCacheSemanticCache",
    "لانجتشين_ريديس_ذاكرة_مؤقتة_لانج_ذاكرة_مؤقتة_سيمانتيك_ذاكرة_مؤقتة_اسم": "langchain_redis.cache.LangCacheSemanticCache.name",
    "لانجتشين_ريديس_ذاكرة_مؤقتة_لانج_ذاكرة_مؤقتة_سيمانتيك_ذاكرة_مؤقتة_اكلير": "langchain_redis.cache.LangCacheSemanticCache.aclear",
    "لانجتشين_ريديس_ذاكرة_مؤقتة_لانج_ذاكرة_مؤقتة_سيمانتيك_ذاكرة_مؤقتة_الوكوب": "langchain_redis.cache.LangCacheSemanticCache.alookup",
    "لانجتشين_ريديس_ذاكرة_مؤقتة_لانج_ذاكرة_مؤقتة_سيمانتيك_ذاكرة_مؤقتة_امسح": "langchain_redis.cache.LangCacheSemanticCache.clear",
    "لانجتشين_ريديس_ذاكرة_مؤقتة_لانج_ذاكرة_مؤقتة_سيمانتيك_ذاكرة_مؤقتة_اوبدات": "langchain_redis.cache.LangCacheSemanticCache.aupdate",
    "لانجتشين_ريديس_ذاكرة_مؤقتة_لانج_ذاكرة_مؤقتة_سيمانتيك_ذاكرة_مؤقتة_حدّث": "langchain_redis.cache.LangCacheSemanticCache.update",
    "لانجتشين_ريديس_ذاكرة_مؤقتة_لانج_ذاكرة_مؤقتة_سيمانتيك_ذاكرة_مؤقتة_لوكوب": "langchain_redis.cache.LangCacheSemanticCache.lookup",
    "لانجتشين_ريديس_ذاكرة_مؤقتة_يمبيدينجس_فيكتوريزير": "langchain_redis.cache.EmbeddingsVectorizer",
    "لانجتشين_ريديس_ذاكرة_مؤقتة_يمبيدينجس_فيكتوريزير_ايمبيد": "langchain_redis.cache.EmbeddingsVectorizer.aembed",
    "لانجتشين_ريديس_ذاكرة_مؤقتة_يمبيدينجس_فيكتوريزير_ايمبيد_كثير": "langchain_redis.cache.EmbeddingsVectorizer.aembed_many",
    "لانجتشين_ريديس_ذاكرة_مؤقتة_يمبيدينجس_فيكتوريزير_يمبيد": "langchain_redis.cache.EmbeddingsVectorizer.embed",
    "لانجتشين_ريديس_ذاكرة_مؤقتة_يمبيدينجس_فيكتوريزير_يمبيد_كثير": "langchain_redis.cache.EmbeddingsVectorizer.embed_many",
    "لانجتشين_ريديس_ذاكرة_مؤقتة_يمبيدينجس_فيكتوريزير_ينكود": "langchain_redis.cache.EmbeddingsVectorizer.encode",
    "لانجتشين_ريديس_فيكتورستوريس_ريديس_فيكتور_ستور": "langchain_redis.vectorstores.RedisVectorStore",
    "لانجتشين_ريديس_فيكتورستوريس_ريديس_فيكتور_ستور_أضف_تيكستس": "langchain_redis.vectorstores.RedisVectorStore.add_texts",
    "لانجتشين_ريديس_فيكتورستوريس_ريديس_فيكتور_ستور_أقصى_مارجينال_ريليفانك_سيرتش": "langchain_redis.vectorstores.RedisVectorStore.max_marginal_relevance_search",
    "لانجتشين_ريديس_فيكتورستوريس_ريديس_فيكتور_ستور_أقصى_مارجينال_ريليفانك_سيرتش_حسب_فيكتور": "langchain_redis.vectorstores.RedisVectorStore.max_marginal_relevance_search_by_vector",
    "لانجتشين_ريديس_فيكتورستوريس_ريديس_فيكتور_ستور_احذف": "langchain_redis.vectorstores.RedisVectorStore.delete",
    "لانجتشين_ريديس_فيكتورستوريس_ريديس_فيكتور_ستور_احذف_حسب_صفّي": "langchain_redis.vectorstores.RedisVectorStore.delete_by_filter",
    "لانجتشين_ريديس_فيكتورستوريس_ريديس_فيكتور_ستور_جلب_حسب_يدس": "langchain_redis.vectorstores.RedisVectorStore.get_by_ids",
    "لانجتشين_ريديس_فيكتورستوريس_ريديس_فيكتور_ستور_سيميلاريتي_سيرتش": "langchain_redis.vectorstores.RedisVectorStore.similarity_search",
    "لانجتشين_ريديس_فيكتورستوريس_ريديس_فيكتور_ستور_سيميلاريتي_سيرتش_حسب_فيكتور": "langchain_redis.vectorstores.RedisVectorStore.similarity_search_by_vector",
    "لانجتشين_ريديس_فيكتورستوريس_ريديس_فيكتور_ستور_سيميلاريتي_سيرتش_ويث_سكور": "langchain_redis.vectorstores.RedisVectorStore.similarity_search_with_score",
    "لانجتشين_ريديس_فيكتورستوريس_ريديس_فيكتور_ستور_سيميلاريتي_سيرتش_ويث_سكور_حسب_فيكتور": "langchain_redis.vectorstores.RedisVectorStore.similarity_search_with_score_by_vector",
    "لانجتشين_ريديس_فيكتورستوريس_ريديس_فيكتور_ستور_فروم_تيكستس": "langchain_redis.vectorstores.RedisVectorStore.from_texts",
    "لانجتشين_ريديس_فيكتورستوريس_ريديس_فيكتور_ستور_فروم_دوكومينتس": "langchain_redis.vectorstores.RedisVectorStore.from_documents",
    "لانجتشين_ريديس_فيكتورستوريس_ريديس_فيكتور_ستور_فروم_يكسيستينج_فهرس": "langchain_redis.vectorstores.RedisVectorStore.from_existing_index",
    "لانجتشين_ريديس_فيكتورستوريس_ريديس_فيكتور_ستور_فول_نص_سيرتش": "langchain_redis.vectorstores.RedisVectorStore.full_text_search",
    "لانجتشين_ريديس_فيكتورستوريس_ريديس_فيكتور_ستور_كونفيرت_فيكتور": "langchain_redis.vectorstores.RedisVectorStore.convert_vector",
    "لانجتشين_ريديس_فيكتورستوريس_ريديس_فيكتور_ستور_هيبريد_سيرتش": "langchain_redis.vectorstores.RedisVectorStore.hybrid_search",
    "لانجتشين_ريديس_فيكتورستوريس_ريديس_فيكتور_ستور_هيبريد_سيرتش_ويث_سكور": "langchain_redis.vectorstores.RedisVectorStore.hybrid_search_with_score",
    "لانجتشين_ريديس_فيكتورستوريس_كوسين_سيميلاريتي": "langchain_redis.vectorstores.cosine_similarity",
    "لانجتشين_ريديس_فيكتورستوريس_ماكسيمال_مارجينال_ريليفانك": "langchain_redis.vectorstores.maximal_marginal_relevance",
    "لانجتشين_ريديس_ميجراتيونس_فهرس_ونيرشيب_ميجراتيون_نتيجة": "langchain_redis.migrations.IndexOwnershipMigrationResult",
    "لانجتشين_ريديس_ميجراتيونس_ميجرات_فهرس_ونيرشيب": "langchain_redis.migrations.migrate_index_ownership",
}

LANGCHAIN_REDIS_CONSTS = {
    "لانجتشين_ريديس_ذاكرة_مؤقتة_NEVER_ديكود": "langchain_redis.cache.NEVER_DECODE",
    "لانجتشين_ريديس_ذاكرة_مؤقتة_TYPE_تشيكينج": "langchain_redis.cache.TYPE_CHECKING",
}

IMPORT_MODULES = ['langchain_redis', 'langchain_redis.cache', 'langchain_redis.chat_message_history', 'langchain_redis.config', 'langchain_redis.migrations', 'langchain_redis.vectorstores']
IMPORT_CHECK = r"(?<![\w.])(?:langchain_redis)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGCHAIN_REDIS_HELP = [
    "# langchain_redis - مكتبة langchain_redis للغة APL",
]

_LANGCHAIN_REDIS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langchain_redis_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGCHAIN_REDIS_CONSTS:
        return LANGCHAIN_REDIS_CONSTS[word]
    if word in LANGCHAIN_REDIS_FUNCS:
        return LANGCHAIN_REDIS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGCHAIN_REDIS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGCHAIN_REDIS_TOKEN.sub(_langchain_redis_replace, text)
