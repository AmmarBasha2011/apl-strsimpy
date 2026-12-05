"""مولّد تلقائياً — مكتبة strsimpy لـ APL.

مكتبة strsimpy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية strsimpy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STRSIMPY_FUNCS = {
    "سترسيمبي_الأطول_كومون_سوبسيكوينك_الأطول_كومون_سوبسيكوينك": "strsimpy.longest_common_subsequence.LongestCommonSubsequence",
    "سترسيمبي_الأطول_كومون_سوبسيكوينك_الأطول_كومون_سوبسيكوينك_ديستانك": "strsimpy.longest_common_subsequence.LongestCommonSubsequence.distance",
    "سترسيمبي_الأطول_كومون_سوبسيكوينك_الأطول_كومون_سوبسيكوينك_طول": "strsimpy.longest_common_subsequence.LongestCommonSubsequence.length",
    "سترسيمبي_باج_باج": "strsimpy.bag.Bag",
    "سترسيمبي_باج_باج_ديستانك": "strsimpy.bag.Bag.distance",
    "سترسيمبي_تانيموتو_تانيموتو": "strsimpy.tanimoto.Tanimoto",
    "سترسيمبي_تانيموتو_تانيموتو_جلب_بروفيل": "strsimpy.tanimoto.Tanimoto.get_profile",
    "سترسيمبي_تانيموتو_تانيموتو_جلب_ك": "strsimpy.tanimoto.Tanimoto.get_k",
    "سترسيمبي_تانيموتو_تانيموتو_ديستانك": "strsimpy.tanimoto.Tanimoto.distance",
    "سترسيمبي_تانيموتو_تانيموتو_سيميلاريتي": "strsimpy.tanimoto.Tanimoto.similarity",
    "سترسيمبي_تفيرسكي_تفيرسكي": "strsimpy.tversky.Tversky",
    "سترسيمبي_تفيرسكي_تفيرسكي_جلب_بروفيل": "strsimpy.tversky.Tversky.get_profile",
    "سترسيمبي_تفيرسكي_تفيرسكي_جلب_ك": "strsimpy.tversky.Tversky.get_k",
    "سترسيمبي_تفيرسكي_تفيرسكي_ديستانك": "strsimpy.tversky.Tversky.distance",
    "سترسيمبي_تفيرسكي_تفيرسكي_سيميلاريتي": "strsimpy.tversky.Tversky.similarity",
    "سترسيمبي_جارو_وينكلير_جارو_وينكلير": "strsimpy.jaro_winkler.JaroWinkler",
    "سترسيمبي_جارو_وينكلير_جارو_وينكلير_جلب_ثريشولد": "strsimpy.jaro_winkler.JaroWinkler.get_threshold",
    "سترسيمبي_جارو_وينكلير_جارو_وينكلير_ديستانك": "strsimpy.jaro_winkler.JaroWinkler.distance",
    "سترسيمبي_جارو_وينكلير_جارو_وينكلير_سيميلاريتي": "strsimpy.jaro_winkler.JaroWinkler.similarity",
    "سترسيمبي_جارو_وينكلير_جارو_وينكلير_مطابقات": "strsimpy.jaro_winkler.JaroWinkler.matches",
    "سترسيمبي_جاكارد_جاكارد": "strsimpy.jaccard.Jaccard",
    "سترسيمبي_جاكارد_جاكارد_جلب_بروفيل": "strsimpy.jaccard.Jaccard.get_profile",
    "سترسيمبي_جاكارد_جاكارد_جلب_ك": "strsimpy.jaccard.Jaccard.get_k",
    "سترسيمبي_جاكارد_جاكارد_ديستانك": "strsimpy.jaccard.Jaccard.distance",
    "سترسيمبي_جاكارد_جاكارد_سيميلاريتي": "strsimpy.jaccard.Jaccard.similarity",
    "سترسيمبي_جوتوه_جوتوه": "strsimpy.gotoh.Gotoh",
    "سترسيمبي_جوتوه_جوتوه_اليجنمينت": "strsimpy.gotoh.Gotoh.alignment",
    "سترسيمبي_جوتوه_جوتوه_سكور": "strsimpy.gotoh.Gotoh.score",
    "سترسيمبي_داميراو_داميراو": "strsimpy.damerau.Damerau",
    "سترسيمبي_داميراو_داميراو_ديستانك": "strsimpy.damerau.Damerau.distance",
    "سترسيمبي_راتكليف_وبيرشيلب_راتكليف_وبيرشيلب": "strsimpy.ratcliff_obershelp.RatcliffObershelp",
    "سترسيمبي_راتكليف_وبيرشيلب_راتكليف_وبيرشيلب_ديستانك": "strsimpy.ratcliff_obershelp.RatcliffObershelp.distance",
    "سترسيمبي_راتكليف_وبيرشيلب_راتكليف_وبيرشيلب_سيميلاريتي": "strsimpy.ratcliff_obershelp.RatcliffObershelp.similarity",
    "سترسيمبي_ستركمب_95_نص_كمب_95": "strsimpy.strcmp95.StrCmp95",
    "سترسيمبي_ستركمب_95_نص_كمب_95_ديستانك": "strsimpy.strcmp95.StrCmp95.distance",
    "سترسيمبي_ستركمب_95_نص_كمب_95_سيميلاريتي": "strsimpy.strcmp95.StrCmp95.similarity",
    "سترسيمبي_سميث_واتيرمان_سميث_واتيرمان": "strsimpy.smith_waterman.SmithWaterman",
    "سترسيمبي_سميث_واتيرمان_سميث_واتيرمان_اليجنمينت": "strsimpy.smith_waterman.SmithWaterman.alignment",
    "سترسيمبي_سميث_واتيرمان_سميث_واتيرمان_سكور": "strsimpy.smith_waterman.SmithWaterman.score",
    "سترسيمبي_سورينسين_ديك_سورينسين_ديك": "strsimpy.sorensen_dice.SorensenDice",
    "سترسيمبي_سورينسين_ديك_سورينسين_ديك_جلب_بروفيل": "strsimpy.sorensen_dice.SorensenDice.get_profile",
    "سترسيمبي_سورينسين_ديك_سورينسين_ديك_جلب_ك": "strsimpy.sorensen_dice.SorensenDice.get_k",
    "سترسيمبي_سورينسين_ديك_سورينسين_ديك_ديستانك": "strsimpy.sorensen_dice.SorensenDice.distance",
    "سترسيمبي_سورينسين_ديك_سورينسين_ديك_سيميلاريتي": "strsimpy.sorensen_dice.SorensenDice.similarity",
    "سترسيمبي_سيفت_4_SIFT4": "strsimpy.sift4.SIFT4",
    "سترسيمبي_سيفت_4_SIFT4_ديستانك": "strsimpy.sift4.SIFT4.distance",
    "سترسيمبي_سيفت_4_SIFT_4_خيارات": "strsimpy.sift4.SIFT4Options",
    "سترسيمبي_سيفت_4_SIFT_4_خيارات_تشاراكتيرفريكوينسيتوكينيزير": "strsimpy.sift4.SIFT4Options.characterfrequencytokenizer",
    "سترسيمبي_سيفت_4_SIFT_4_خيارات_ديستانك": "strsimpy.sift4.SIFT4Options.distance",
    "سترسيمبي_سيفت_4_SIFT_4_خيارات_ريواردلينجثيفالواتور": "strsimpy.sift4.SIFT4Options.rewardlengthevaluator",
    "سترسيمبي_سيفت_4_SIFT_4_خيارات_ريواردلينجثيفالواتور_2": "strsimpy.sift4.SIFT4Options.rewardlengthevaluator2",
    "سترسيمبي_سيفت_4_SIFT_4_خيارات_سيفت_4_توكينماتشير": "strsimpy.sift4.SIFT4Options.sift4tokenmatcher",
    "سترسيمبي_سيفت_4_SIFT_4_خيارات_سيفت_4_ماتشينجيفالواتور": "strsimpy.sift4.SIFT4Options.sift4matchingevaluator",
    "سترسيمبي_سيفت_4_SIFT_4_خيارات_لونجيرترانسبوسيتيونساريموريكوستلي": "strsimpy.sift4.SIFT4Options.longertranspositionsaremorecostly",
    "سترسيمبي_سيفت_4_SIFT_4_خيارات_نجرامتوكينيزير": "strsimpy.sift4.SIFT4Options.ngramtokenizer",
    "سترسيمبي_سيفت_4_SIFT_4_خيارات_وردسبليتوكينيزير": "strsimpy.sift4.SIFT4Options.wordsplittokenizer",
    "سترسيمبي_شينجل_باسيد_شينجل_باسيد": "strsimpy.shingle_based.ShingleBased",
    "سترسيمبي_شينجل_باسيد_شينجل_باسيد_جلب_بروفيل": "strsimpy.shingle_based.ShingleBased.get_profile",
    "سترسيمبي_شينجل_باسيد_شينجل_باسيد_جلب_ك": "strsimpy.shingle_based.ShingleBased.get_k",
    "سترسيمبي_قجرام_Q_جرام": "strsimpy.qgram.QGram",
    "سترسيمبي_قجرام_Q_جرام_جلب_بروفيل": "strsimpy.qgram.QGram.get_profile",
    "سترسيمبي_قجرام_Q_جرام_جلب_ك": "strsimpy.qgram.QGram.get_k",
    "سترسيمبي_قجرام_Q_جرام_ديستانك": "strsimpy.qgram.QGram.distance",
    "سترسيمبي_قجرام_Q_جرام_ديستانك_بروفيل": "strsimpy.qgram.QGram.distance_profile",
    "سترسيمبي_كوسين_كوسين": "strsimpy.cosine.Cosine",
    "سترسيمبي_كوسين_كوسين_جلب_بروفيل": "strsimpy.cosine.Cosine.get_profile",
    "سترسيمبي_كوسين_كوسين_جلب_ك": "strsimpy.cosine.Cosine.get_k",
    "سترسيمبي_كوسين_كوسين_ديستانك": "strsimpy.cosine.Cosine.distance",
    "سترسيمبي_كوسين_كوسين_سيميلاريتي": "strsimpy.cosine.Cosine.similarity",
    "سترسيمبي_كوسين_كوسين_سيميلاريتي_بروفيليس": "strsimpy.cosine.Cosine.similarity_profiles",
    "سترسيمبي_ليفينشتين_ليفينشتين": "strsimpy.levenshtein.Levenshtein",
    "سترسيمبي_ليفينشتين_ليفينشتين_ديستانك": "strsimpy.levenshtein.Levenshtein.distance",
    "سترسيمبي_متري_لكس_متري_LCS": "strsimpy.metric_lcs.MetricLCS",
    "سترسيمبي_متري_لكس_متري_LCS_ديستانك": "strsimpy.metric_lcs.MetricLCS.distance",
    "سترسيمبي_مليبنس_مليبنس": "strsimpy.mlipns.MLIPNS",
    "سترسيمبي_مليبنس_مليبنس_ديستانك": "strsimpy.mlipns.MLIPNS.distance",
    "سترسيمبي_مليبنس_مليبنس_سيميلاريتي": "strsimpy.mlipns.MLIPNS.similarity",
    "سترسيمبي_مونج_يلكان_مونج_يلكان": "strsimpy.monge_elkan.MongeElkan",
    "سترسيمبي_مونج_يلكان_مونج_يلكان_ديستانك": "strsimpy.monge_elkan.MongeElkan.distance",
    "سترسيمبي_مونج_يلكان_مونج_يلكان_سيميلاريتي": "strsimpy.monge_elkan.MongeElkan.similarity",
    "سترسيمبي_نجرام_N_جرام": "strsimpy.ngram.NGram",
    "سترسيمبي_نجرام_N_جرام_ديستانك": "strsimpy.ngram.NGram.distance",
    "سترسيمبي_نص_ديستانك_متري_نص_ديستانك": "strsimpy.string_distance.MetricStringDistance",
    "سترسيمبي_نص_ديستانك_متري_نص_ديستانك_ديستانك": "strsimpy.string_distance.MetricStringDistance.distance",
    "سترسيمبي_نص_ديستانك_نص_ديستانك": "strsimpy.string_distance.StringDistance",
    "سترسيمبي_نص_ديستانك_نص_ديستانك_ديستانك": "strsimpy.string_distance.StringDistance.distance",
    "سترسيمبي_نص_ديستانك_نورماليزيد_نص_ديستانك": "strsimpy.string_distance.NormalizedStringDistance",
    "سترسيمبي_نص_ديستانك_نورماليزيد_نص_ديستانك_ديستانك": "strsimpy.string_distance.NormalizedStringDistance.distance",
    "سترسيمبي_نص_سيميلاريتي_نص_سيميلاريتي": "strsimpy.string_similarity.StringSimilarity",
    "سترسيمبي_نص_سيميلاريتي_نص_سيميلاريتي_سيميلاريتي": "strsimpy.string_similarity.StringSimilarity.similarity",
    "سترسيمبي_نص_سيميلاريتي_نورماليزيد_نص_سيميلاريتي": "strsimpy.string_similarity.NormalizedStringSimilarity",
    "سترسيمبي_نص_سيميلاريتي_نورماليزيد_نص_سيميلاريتي_سيميلاريتي": "strsimpy.string_similarity.NormalizedStringSimilarity.similarity",
    "سترسيمبي_نورماليزيد_كومبريسيون_ديستانك_نورماليزيد_كومبريسيون_ديستانك": "strsimpy.normalized_compression_distance.NormalizedCompressionDistance",
    "سترسيمبي_نورماليزيد_كومبريسيون_ديستانك_نورماليزيد_كومبريسيون_ديستانك_ديستانك": "strsimpy.normalized_compression_distance.NormalizedCompressionDistance.distance",
    "سترسيمبي_نورماليزيد_ليفينشتين_نورماليزيد_ليفينشتين": "strsimpy.normalized_levenshtein.NormalizedLevenshtein",
    "سترسيمبي_نورماليزيد_ليفينشتين_نورماليزيد_ليفينشتين_ديستانك": "strsimpy.normalized_levenshtein.NormalizedLevenshtein.distance",
    "سترسيمبي_نورماليزيد_ليفينشتين_نورماليزيد_ليفينشتين_سيميلاريتي": "strsimpy.normalized_levenshtein.NormalizedLevenshtein.similarity",
    "سترسيمبي_نيدليمان_ونستش_نيدليمان_ونستش": "strsimpy.needleman_wunsch.NeedlemanWunsch",
    "سترسيمبي_نيدليمان_ونستش_نيدليمان_ونستش_اليجنمينت": "strsimpy.needleman_wunsch.NeedlemanWunsch.alignment",
    "سترسيمبي_نيدليمان_ونستش_نيدليمان_ونستش_سكور": "strsimpy.needleman_wunsch.NeedlemanWunsch.score",
    "سترسيمبي_وبتيمال_نص_اليجنمينت_وبتيمال_نص_اليجنمينت": "strsimpy.optimal_string_alignment.OptimalStringAlignment",
    "سترسيمبي_وبتيمال_نص_اليجنمينت_وبتيمال_نص_اليجنمينت_اليجنمينت": "strsimpy.optimal_string_alignment.OptimalStringAlignment.alignment",
    "سترسيمبي_وبتيمال_نص_اليجنمينت_وبتيمال_نص_اليجنمينت_ديستانك": "strsimpy.optimal_string_alignment.OptimalStringAlignment.distance",
    "سترسيمبي_وفيرلاب_كويفيسينت_وفيرلاب_كويفيسينت": "strsimpy.overlap_coefficient.OverlapCoefficient",
    "سترسيمبي_وفيرلاب_كويفيسينت_وفيرلاب_كويفيسينت_جلب_بروفيل": "strsimpy.overlap_coefficient.OverlapCoefficient.get_profile",
    "سترسيمبي_وفيرلاب_كويفيسينت_وفيرلاب_كويفيسينت_جلب_ك": "strsimpy.overlap_coefficient.OverlapCoefficient.get_k",
    "سترسيمبي_وفيرلاب_كويفيسينت_وفيرلاب_كويفيسينت_ديستانك": "strsimpy.overlap_coefficient.OverlapCoefficient.distance",
    "سترسيمبي_وفيرلاب_كويفيسينت_وفيرلاب_كويفيسينت_سيميلاريتي": "strsimpy.overlap_coefficient.OverlapCoefficient.similarity",
    "سترسيمبي_ويغتيد_ليفينشتين_افتراضي_ديليتيون_كوست": "strsimpy.weighted_levenshtein.default_deletion_cost",
    "سترسيمبي_ويغتيد_ليفينشتين_افتراضي_سوبستيتوتيون_كوست": "strsimpy.weighted_levenshtein.default_substitution_cost",
    "سترسيمبي_ويغتيد_ليفينشتين_افتراضي_ينسيرتيون_كوست": "strsimpy.weighted_levenshtein.default_insertion_cost",
    "سترسيمبي_ويغتيد_ليفينشتين_ويغتيد_ليفينشتين": "strsimpy.weighted_levenshtein.WeightedLevenshtein",
    "سترسيمبي_ويغتيد_ليفينشتين_ويغتيد_ليفينشتين_ديستانك": "strsimpy.weighted_levenshtein.WeightedLevenshtein.distance",
}

STRSIMPY_CONSTS = {
}

IMPORT_MODULES = ['strsimpy', 'strsimpy.bag', 'strsimpy.cosine', 'strsimpy.damerau', 'strsimpy.gotoh', 'strsimpy.jaccard', 'strsimpy.jaro_winkler', 'strsimpy.levenshtein', 'strsimpy.longest_common_subsequence', 'strsimpy.metric_lcs', 'strsimpy.mlipns', 'strsimpy.monge_elkan', 'strsimpy.needleman_wunsch', 'strsimpy.ngram', 'strsimpy.normalized_compression_distance', 'strsimpy.normalized_levenshtein', 'strsimpy.optimal_string_alignment', 'strsimpy.overlap_coefficient', 'strsimpy.qgram', 'strsimpy.ratcliff_obershelp', 'strsimpy.shingle_based', 'strsimpy.sift4', 'strsimpy.smith_waterman', 'strsimpy.sorensen_dice', 'strsimpy.strcmp95', 'strsimpy.string_distance', 'strsimpy.string_similarity', 'strsimpy.tanimoto', 'strsimpy.tversky', 'strsimpy.weighted_levenshtein']
IMPORT_CHECK = r"(?<![\w.])(?:strsimpy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STRSIMPY_HELP = [
    "# strsimpy - مكتبة strsimpy للغة APL",
]

_STRSIMPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _strsimpy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STRSIMPY_CONSTS:
        return STRSIMPY_CONSTS[word]
    if word in STRSIMPY_FUNCS:
        return STRSIMPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STRSIMPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STRSIMPY_TOKEN.sub(_strsimpy_replace, text)
