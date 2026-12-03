"""مولّد تلقائياً — مكتبة polygon لـ APL.

بيانات بوليجون.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية polygon، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

POLYGON_FUNCS = {
    "بوليجون_ريست_كلينت_REST_كلينت": "polygon.rest.client.RESTClient",
    "بوليجون_ريست_كلينت_REST_كلينت_أغلق": "polygon.rest.client.RESTClient.close",
    "بوليجون_ريست_كلينت_REST_كلينت_ريفيرينك_تيكير_أنواع": "polygon.rest.client.RESTClient.reference_ticker_types",
    "بوليجون_ريست_كلينت_REST_كلينت_ريفيرينك_تيكير_ديتيلس": "polygon.rest.client.RESTClient.reference_ticker_details",
    "بوليجون_ريست_كلينت_REST_كلينت_ريفيرينك_تيكير_ديتيلس_فكس": "polygon.rest.client.RESTClient.reference_ticker_details_vx",
    "بوليجون_ريست_كلينت_REST_كلينت_ريفيرينك_تيكير_نيوس": "polygon.rest.client.RESTClient.reference_ticker_news",
    "بوليجون_ريست_كلينت_REST_كلينت_ريفيرينك_تيكير_نيوس_ف_2": "polygon.rest.client.RESTClient.reference_ticker_news_v2",
    "بوليجون_ريست_كلينت_REST_كلينت_ريفيرينك_تيكيرس": "polygon.rest.client.RESTClient.reference_tickers",
    "بوليجون_ريست_كلينت_REST_كلينت_ريفيرينك_تيكيرس_ف_3": "polygon.rest.client.RESTClient.reference_tickers_v3",
    "بوليجون_ريست_كلينت_REST_كلينت_ريفيرينك_ستوك_ديفيديندس": "polygon.rest.client.RESTClient.reference_stock_dividends",
    "بوليجون_ريست_كلينت_REST_كلينت_ريفيرينك_ستوك_سبليتس": "polygon.rest.client.RESTClient.reference_stock_splits",
    "بوليجون_ريست_كلينت_REST_كلينت_ريفيرينك_ستوك_فينانسيالس": "polygon.rest.client.RESTClient.reference_stock_financials",
    "بوليجون_ريست_كلينت_REST_كلينت_ريفيرينك_لوكاليس": "polygon.rest.client.RESTClient.reference_locales",
    "بوليجون_ريست_كلينت_REST_كلينت_ريفيرينك_ماركيت_ستاتوس": "polygon.rest.client.RESTClient.reference_market_status",
    "بوليجون_ريست_كلينت_REST_كلينت_ريفيرينك_ماركيت_هوليديس": "polygon.rest.client.RESTClient.reference_market_holidays",
    "بوليجون_ريست_كلينت_REST_كلينت_ريفيرينك_ماركيتس": "polygon.rest.client.RESTClient.reference_markets",
    "بوليجون_ريست_كلينت_REST_كلينت_ستوكس_يكويتيس_آخر_تراد_فور_ا_سيمبول": "polygon.rest.client.RESTClient.stocks_equities_last_trade_for_a_symbol",
    "بوليجون_ريست_كلينت_REST_كلينت_ستوكس_يكويتيس_آخر_كوت_فور_ا_سيمبول": "polygon.rest.client.RESTClient.stocks_equities_last_quote_for_a_symbol",
    "بوليجون_ريست_كلينت_REST_كلينت_ستوكس_يكويتيس_اجريجاتيس": "polygon.rest.client.RESTClient.stocks_equities_aggregates",
    "بوليجون_ريست_كلينت_REST_كلينت_ستوكس_يكويتيس_بريفياوس_أغلق": "polygon.rest.client.RESTClient.stocks_equities_previous_close",
    "بوليجون_ريست_كلينت_REST_كلينت_ستوكس_يكويتيس_ديلي_افتح_أغلق": "polygon.rest.client.RESTClient.stocks_equities_daily_open_close",
    "بوليجون_ريست_كلينت_REST_كلينت_ستوكس_يكويتيس_سنابشوت_جينيرس_لوسيرس": "polygon.rest.client.RESTClient.stocks_equities_snapshot_gainers_losers",
    "بوليجون_ريست_كلينت_REST_كلينت_ستوكس_يكويتيس_سنابشوت_سينجل_تيكير": "polygon.rest.client.RESTClient.stocks_equities_snapshot_single_ticker",
    "بوليجون_ريست_كلينت_REST_كلينت_ستوكس_يكويتيس_سنابشوت_كل_تيكيرس": "polygon.rest.client.RESTClient.stocks_equities_snapshot_all_tickers",
    "بوليجون_ريست_كلينت_REST_كلينت_ستوكس_يكويتيس_شرط_مابينجس": "polygon.rest.client.RESTClient.stocks_equities_condition_mappings",
    "بوليجون_ريست_كلينت_REST_كلينت_ستوكس_يكويتيس_مجمّع_ديلي": "polygon.rest.client.RESTClient.stocks_equities_grouped_daily",
    "بوليجون_ريست_كلينت_REST_كلينت_ستوكس_يكويتيس_هيستوريك_تراديس": "polygon.rest.client.RESTClient.stocks_equities_historic_trades",
    "بوليجون_ريست_كلينت_REST_كلينت_ستوكس_يكويتيس_هيستوريك_كوتيس": "polygon.rest.client.RESTClient.stocks_equities_historic_quotes",
    "بوليجون_ريست_كلينت_REST_كلينت_ستوكس_يكويتيس_يكستشانجيس": "polygon.rest.client.RESTClient.stocks_equities_exchanges",
    "بوليجون_ريست_كلينت_REST_كلينت_فوريكس_كورينسيس_آخر_كوت_فور_ا_كورينسي_زوج": "polygon.rest.client.RESTClient.forex_currencies_last_quote_for_a_currency_pair",
    "بوليجون_ريست_كلينت_REST_كلينت_فوريكس_كورينسيس_اجريجاتيس": "polygon.rest.client.RESTClient.forex_currencies_aggregates",
    "بوليجون_ريست_كلينت_REST_كلينت_فوريكس_كورينسيس_بريفياوس_أغلق": "polygon.rest.client.RESTClient.forex_currencies_previous_close",
    "بوليجون_ريست_كلينت_REST_كلينت_فوريكس_كورينسيس_ريل_وقت_كورينسي_كونفيرسيون": "polygon.rest.client.RESTClient.forex_currencies_real_time_currency_conversion",
    "بوليجون_ريست_كلينت_REST_كلينت_فوريكس_كورينسيس_سنابشوت_جينيرس_لوسيرس": "polygon.rest.client.RESTClient.forex_currencies_snapshot_gainers_losers",
    "بوليجون_ريست_كلينت_REST_كلينت_فوريكس_كورينسيس_سنابشوت_سينجل_تيكير": "polygon.rest.client.RESTClient.forex_currencies_snapshot_single_ticker",
    "بوليجون_ريست_كلينت_REST_كلينت_فوريكس_كورينسيس_سنابشوت_كل_تيكيرس": "polygon.rest.client.RESTClient.forex_currencies_snapshot_all_tickers",
    "بوليجون_ريست_كلينت_REST_كلينت_فوريكس_كورينسيس_مجمّع_ديلي": "polygon.rest.client.RESTClient.forex_currencies_grouped_daily",
    "بوليجون_ريست_كلينت_REST_كلينت_فوريكس_كورينسيس_هيستوريك_فوريكس_تيكس": "polygon.rest.client.RESTClient.forex_currencies_historic_forex_ticks",
    "بوليجون_ريست_كلينت_REST_كلينت_كريبتو_آخر_تراد_فور_ا_كريبتو_زوج": "polygon.rest.client.RESTClient.crypto_last_trade_for_a_crypto_pair",
    "بوليجون_ريست_كلينت_REST_كلينت_كريبتو_اجريجاتيس": "polygon.rest.client.RESTClient.crypto_aggregates",
    "بوليجون_ريست_كلينت_REST_كلينت_كريبتو_بريفياوس_أغلق": "polygon.rest.client.RESTClient.crypto_previous_close",
    "بوليجون_ريست_كلينت_REST_كلينت_كريبتو_ديلي_افتح_أغلق": "polygon.rest.client.RESTClient.crypto_daily_open_close",
    "بوليجون_ريست_كلينت_REST_كلينت_كريبتو_سنابشوت_جينيرس_لوسيرس": "polygon.rest.client.RESTClient.crypto_snapshot_gainers_losers",
    "بوليجون_ريست_كلينت_REST_كلينت_كريبتو_سنابشوت_سينجل_تيكير": "polygon.rest.client.RESTClient.crypto_snapshot_single_ticker",
    "بوليجون_ريست_كلينت_REST_كلينت_كريبتو_سنابشوت_سينجل_تيكير_فول_بوك": "polygon.rest.client.RESTClient.crypto_snapshot_single_ticker_full_book",
    "بوليجون_ريست_كلينت_REST_كلينت_كريبتو_سنابشوت_كل_تيكيرس": "polygon.rest.client.RESTClient.crypto_snapshot_all_tickers",
    "بوليجون_ريست_كلينت_REST_كلينت_كريبتو_كريبتو_يكستشانجيس": "polygon.rest.client.RESTClient.crypto_crypto_exchanges",
    "بوليجون_ريست_كلينت_REST_كلينت_كريبتو_مجمّع_ديلي": "polygon.rest.client.RESTClient.crypto_grouped_daily",
    "بوليجون_ريست_كلينت_REST_كلينت_كريبتو_هيستوريك_كريبتو_تراديس": "polygon.rest.client.RESTClient.crypto_historic_crypto_trades",
    "بوليجون_ريست_كلينت_REST_كلينت_هيستوريك_تراديس_ف_2": "polygon.rest.client.RESTClient.historic_trades_v2",
    "بوليجون_ريست_كلينت_REST_كلينت_هيستوريك_ن_بو_كوتيس_ف_2": "polygon.rest.client.RESTClient.historic_n___bbo_quotes_v2",
    "بوليجون_ريست_موديلس_ديفينيتيونس_آخر_تراد": "polygon.rest.models.definitions.LastTrade",
    "بوليجون_ريست_موديلس_ديفينيتيونس_آخر_فوريكس_تراد": "polygon.rest.models.definitions.LastForexTrade",
    "بوليجون_ريست_موديلس_ديفينيتيونس_آخر_فوريكس_كوت": "polygon.rest.models.definitions.LastForexQuote",
    "بوليجون_ريست_موديلس_ديفينيتيونس_آخر_كوت": "polygon.rest.models.definitions.LastQuote",
    "بوليجون_ريست_موديلس_ديفينيتيونس_اج_ريسبونس": "polygon.rest.models.definitions.AggResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_اجريجات": "polygon.rest.models.definitions.Aggregate",
    "بوليجون_ريست_موديلس_ديفينيتيونس_اجف_2": "polygon.rest.models.definitions.Aggv2",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ادريس": "polygon.rest.models.definitions.Address",
    "بوليجون_ريست_موديلس_ديفينيتيونس_اناليست_راتينجس": "polygon.rest.models.definitions.AnalystRatings",
    "بوليجون_ريست_موديلس_ديفينيتيونس_بوبليشير": "polygon.rest.models.definitions.Publisher",
    "بوليجون_ريست_موديلس_ديفينيتيونس_تراد": "polygon.rest.models.definitions.Trade",
    "بوليجون_ريست_موديلس_ديفينيتيونس_تيكير": "polygon.rest.models.definitions.Ticker",
    "بوليجون_ريست_موديلس_ديفينيتيونس_خطأ": "polygon.rest.models.definitions.Error",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ديفيديند": "polygon.rest.models.definitions.Dividend",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ديفينيتيون": "polygon.rest.models.definitions.Definition",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ديفينيتيون_ونمارشال_جسون": "polygon.rest.models.definitions.Definition.unmarshal_json",
    "بوليجون_ريست_موديلس_ديفينيتيونس_راتينج_سيكتيون": "polygon.rest.models.definitions.RatingSection",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ريفيرينك_تيكير_أنواع_ابي_ريسبونس": "polygon.rest.models.definitions.ReferenceTickerTypesApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ريفيرينك_تيكير_ديتيلس_V_3_ابي_ريسبونس": "polygon.rest.models.definitions.ReferenceTickerDetailsV3ApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ريفيرينك_تيكير_ديتيلس_ابي_ريسبونس": "polygon.rest.models.definitions.ReferenceTickerDetailsApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ريفيرينك_تيكير_نيوس_V_2_ابي_ريسبونس": "polygon.rest.models.definitions.ReferenceTickerNewsV2ApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ريفيرينك_تيكير_نيوس_ابي_ريسبونس": "polygon.rest.models.definitions.ReferenceTickerNewsApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ريفيرينك_تيكيرس_V_3_ابي_ريسبونس": "polygon.rest.models.definitions.ReferenceTickersV3ApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ريفيرينك_تيكيرس_ابي_ريسبونس": "polygon.rest.models.definitions.ReferenceTickersApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ريفيرينك_ستوك_ديفيديندس_ابي_ريسبونس": "polygon.rest.models.definitions.ReferenceStockDividendsApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ريفيرينك_ستوك_سبليتس_ابي_ريسبونس": "polygon.rest.models.definitions.ReferenceStockSplitsApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ريفيرينك_ستوك_فينانسيالس_ابي_ريسبونس": "polygon.rest.models.definitions.ReferenceStockFinancialsApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ريفيرينك_لوكاليس_ابي_ريسبونس": "polygon.rest.models.definitions.ReferenceLocalesApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ريفيرينك_ماركيت_ستاتوس_ابي_ريسبونس": "polygon.rest.models.definitions.ReferenceMarketStatusApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ريفيرينك_ماركيت_هوليديس_ابي_ريسبونس": "polygon.rest.models.definitions.ReferenceMarketHolidaysApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ريفيرينك_ماركيتس_ابي_ريسبونس": "polygon.rest.models.definitions.ReferenceMarketsApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ستوكس_V_2_NBBO": "polygon.rest.models.definitions.StocksV2NBBO",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ستوكس_V_2_تراد": "polygon.rest.models.definitions.StocksV2Trade",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ستوكس_سنابشوت_اج": "polygon.rest.models.definitions.StocksSnapshotAgg",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ستوكس_سنابشوت_بوك_عنصر": "polygon.rest.models.definitions.StocksSnapshotBookItem",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ستوكس_سنابشوت_تيكير": "polygon.rest.models.definitions.StocksSnapshotTicker",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ستوكس_سنابشوت_تيكير_بوك": "polygon.rest.models.definitions.StocksSnapshotTickerBook",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ستوكس_سنابشوت_كوت": "polygon.rest.models.definitions.StocksSnapshotQuote",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ستوكس_يكويتيس_آخر_تراد_فور_A_سيمبول_ابي_ريسبونس": "polygon.rest.models.definitions.StocksEquitiesLastTradeForASymbolApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ستوكس_يكويتيس_آخر_كوت_فور_A_سيمبول_ابي_ريسبونس": "polygon.rest.models.definitions.StocksEquitiesLastQuoteForASymbolApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ستوكس_يكويتيس_اجريجاتيس_ابي_ريسبونس": "polygon.rest.models.definitions.StocksEquitiesAggregatesApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ستوكس_يكويتيس_بريفياوس_أغلق_ابي_ريسبونس": "polygon.rest.models.definitions.StocksEquitiesPreviousCloseApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ستوكس_يكويتيس_ديلي_افتح_أغلق_ابي_ريسبونس": "polygon.rest.models.definitions.StocksEquitiesDailyOpenCloseApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ستوكس_يكويتيس_سنابشوت_جينيرس_لوسيرس_ابي_ريسبونس": "polygon.rest.models.definitions.StocksEquitiesSnapshotGainersLosersApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ستوكس_يكويتيس_سنابشوت_سينجل_تيكير_ابي_ريسبونس": "polygon.rest.models.definitions.StocksEquitiesSnapshotSingleTickerApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ستوكس_يكويتيس_سنابشوت_كل_تيكيرس_ابي_ريسبونس": "polygon.rest.models.definitions.StocksEquitiesSnapshotAllTickersApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ستوكس_يكويتيس_شرط_مابينجس_ابي_ريسبونس": "polygon.rest.models.definitions.StocksEquitiesConditionMappingsApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ستوكس_يكويتيس_مجمّع_ديلي_ابي_ريسبونس": "polygon.rest.models.definitions.StocksEquitiesGroupedDailyApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ستوكس_يكويتيس_هيستوريك_تراديس_ابي_ريسبونس": "polygon.rest.models.definitions.StocksEquitiesHistoricTradesApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ستوكس_يكويتيس_هيستوريك_كوتيس_ابي_ريسبونس": "polygon.rest.models.definitions.StocksEquitiesHistoricQuotesApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ستوكس_يكويتيس_يكستشانجيس_ابي_ريسبونس": "polygon.rest.models.definitions.StocksEquitiesExchangesApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_سيمبول": "polygon.rest.models.definitions.Symbol",
    "بوليجون_ريست_موديلس_ديفينيتيونس_سيمبول_V_3": "polygon.rest.models.definitions.SymbolV3",
    "بوليجون_ريست_موديلس_ديفينيتيونس_فوريكس": "polygon.rest.models.definitions.Forex",
    "بوليجون_ريست_موديلس_ديفينيتيونس_فوريكس_اجريجات": "polygon.rest.models.definitions.ForexAggregate",
    "بوليجون_ريست_موديلس_ديفينيتيونس_فوريكس_سنابشوت_اج": "polygon.rest.models.definitions.ForexSnapshotAgg",
    "بوليجون_ريست_موديلس_ديفينيتيونس_فوريكس_سنابشوت_تيكير": "polygon.rest.models.definitions.ForexSnapshotTicker",
    "بوليجون_ريست_موديلس_ديفينيتيونس_فوريكس_كورينسيس_آخر_كوت_فور_A_كورينسي_زوج_ابي_ريسبونس": "polygon.rest.models.definitions.ForexCurrenciesLastQuoteForACurrencyPairApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_فوريكس_كورينسيس_بريفياوس_أغلق_ابي_ريسبونس": "polygon.rest.models.definitions.ForexCurrenciesPreviousCloseApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_فوريكس_كورينسيس_ريل_وقت_كورينسي_كونفيرسيون_ابي_ريسبونس": "polygon.rest.models.definitions.ForexCurrenciesRealTimeCurrencyConversionApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_فوريكس_كورينسيس_سنابشوت_جينيرس_لوسيرس_ابي_ريسبونس": "polygon.rest.models.definitions.ForexCurrenciesSnapshotGainersLosersApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_فوريكس_كورينسيس_سنابشوت_سينجل_تيكير_ابي_ريسبونس": "polygon.rest.models.definitions.ForexCurrenciesSnapshotSingleTickerApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_فوريكس_كورينسيس_سنابشوت_كل_تيكيرس_ابي_ريسبونس": "polygon.rest.models.definitions.ForexCurrenciesSnapshotAllTickersApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_فوريكس_كورينسيس_مجمّع_ديلي_ابي_ريسبونس": "polygon.rest.models.definitions.ForexCurrenciesGroupedDailyApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_فوريكس_كورينسيس_هيستوريك_فوريكس_تيكس_ابي_ريسبونس": "polygon.rest.models.definitions.ForexCurrenciesHistoricForexTicksApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_فينانسيال": "polygon.rest.models.definitions.Financial",
    "بوليجون_ريست_موديلس_ديفينيتيونس_فينانسيالس": "polygon.rest.models.definitions.Financials",
    "بوليجون_ريست_موديلس_ديفينيتيونس_قسّم": "polygon.rest.models.definitions.Split",
    "بوليجون_ريست_موديلس_ديفينيتيونس_كريبتو_آخر_تراد_فور_A_كريبتو_زوج_ابي_ريسبونس": "polygon.rest.models.definitions.CryptoLastTradeForACryptoPairApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_كريبتو_بريفياوس_أغلق_ابي_ريسبونس": "polygon.rest.models.definitions.CryptoPreviousCloseApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_كريبتو_تيك": "polygon.rest.models.definitions.CryptoTick",
    "بوليجون_ريست_موديلس_ديفينيتيونس_كريبتو_تيك_جسون": "polygon.rest.models.definitions.CryptoTickJson",
    "بوليجون_ريست_موديلس_ديفينيتيونس_كريبتو_ديلي_افتح_أغلق_ابي_ريسبونس": "polygon.rest.models.definitions.CryptoDailyOpenCloseApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_كريبتو_سنابشوت_اج": "polygon.rest.models.definitions.CryptoSnapshotAgg",
    "بوليجون_ريست_موديلس_ديفينيتيونس_كريبتو_سنابشوت_بوك_عنصر": "polygon.rest.models.definitions.CryptoSnapshotBookItem",
    "بوليجون_ريست_موديلس_ديفينيتيونس_كريبتو_سنابشوت_تيكير": "polygon.rest.models.definitions.CryptoSnapshotTicker",
    "بوليجون_ريست_موديلس_ديفينيتيونس_كريبتو_سنابشوت_تيكير_بوك": "polygon.rest.models.definitions.CryptoSnapshotTickerBook",
    "بوليجون_ريست_موديلس_ديفينيتيونس_كريبتو_سنابشوت_جينيرس_لوسيرس_ابي_ريسبونس": "polygon.rest.models.definitions.CryptoSnapshotGainersLosersApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_كريبتو_سنابشوت_سينجل_تيكير_ابي_ريسبونس": "polygon.rest.models.definitions.CryptoSnapshotSingleTickerApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_كريبتو_سنابشوت_سينجل_تيكير_فول_بوك_ابي_ريسبونس": "polygon.rest.models.definitions.CryptoSnapshotSingleTickerFullBookApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_كريبتو_سنابشوت_كل_تيكيرس_ابي_ريسبونس": "polygon.rest.models.definitions.CryptoSnapshotAllTickersApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_كريبتو_كريبتو_يكستشانجيس_ابي_ريسبونس": "polygon.rest.models.definitions.CryptoCryptoExchangesApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_كريبتو_مجمّع_ديلي_ابي_ريسبونس": "polygon.rest.models.definitions.CryptoGroupedDailyApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_كريبتو_هيستوريك_كريبتو_تراديس_ابي_ريسبونس": "polygon.rest.models.definitions.CryptoHistoricCryptoTradesApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_كريبتو_يكستشانج": "polygon.rest.models.definitions.CryptoExchange",
    "بوليجون_ريست_موديلس_ديفينيتيونس_كوت": "polygon.rest.models.definitions.Quote",
    "بوليجون_ريست_موديلس_ديفينيتيونس_كورينسيس_اجريجاتيس_ابي_ريسبونس": "polygon.rest.models.definitions.CurrenciesAggregatesApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_كومباني": "polygon.rest.models.definitions.Company",
    "بوليجون_ريست_موديلس_ديفينيتيونس_كومباني_V_3": "polygon.rest.models.definitions.CompanyV3",
    "بوليجون_ريست_موديلس_ديفينيتيونس_كونفليكت": "polygon.rest.models.definitions.Conflict",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ماركيت_ستاتوس": "polygon.rest.models.definitions.MarketStatus",
    "بوليجون_ريست_موديلس_ديفينيتيونس_ماركيت_هوليدي": "polygon.rest.models.definitions.MarketHoliday",
    "بوليجون_ريست_موديلس_ديفينيتيونس_نوت_فاوند": "polygon.rest.models.definitions.NotFound",
    "بوليجون_ريست_موديلس_ديفينيتيونس_نيوس": "polygon.rest.models.definitions.News",
    "بوليجون_ريست_موديلس_ديفينيتيونس_نيوس_V_2": "polygon.rest.models.definitions.NewsV2",
    "بوليجون_ريست_موديلس_ديفينيتيونس_هيست_تراد": "polygon.rest.models.definitions.HistTrade",
    "بوليجون_ريست_موديلس_ديفينيتيونس_هيستوريك_N_بو_كوتيس_V_2_ابي_ريسبونس": "polygon.rest.models.definitions.HistoricNBboQuotesV2ApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_هيستوريك_تراديس_V_2_ابي_ريسبونس": "polygon.rest.models.definitions.HistoricTradesV2ApiResponse",
    "بوليجون_ريست_موديلس_ديفينيتيونس_وناوثوريزيد": "polygon.rest.models.definitions.Unauthorized",
    "بوليجون_ريست_موديلس_ديفينيتيونس_يرنينج": "polygon.rest.models.definitions.Earning",
    "بوليجون_ريست_موديلس_ديفينيتيونس_يكستشانج": "polygon.rest.models.definitions.Exchange",
    "بوليجون_ريست_موديلس_ونمارشال_ونمارشال_جسون": "polygon.rest.models.unmarshal.unmarshal_json",
    "بوليجون_ويبسوكيت_ويبسوكيت_كلينت_ويب_سوكيت_كلينت": "polygon.websocket.websocket_client.WebSocketClient",
    "بوليجون_ويبسوكيت_ويبسوكيت_كلينت_ويب_سوكيت_كلينت_أغلق_كونيكتيون": "polygon.websocket.websocket_client.WebSocketClient.close_connection",
    "بوليجون_ويبسوكيت_ويبسوكيت_كلينت_ويب_سوكيت_كلينت_سوبسكريب": "polygon.websocket.websocket_client.WebSocketClient.subscribe",
    "بوليجون_ويبسوكيت_ويبسوكيت_كلينت_ويب_سوكيت_كلينت_شغّل": "polygon.websocket.websocket_client.WebSocketClient.run",
    "بوليجون_ويبسوكيت_ويبسوكيت_كلينت_ويب_سوكيت_كلينت_شغّل_اسينك": "polygon.websocket.websocket_client.WebSocketClient.run_async",
    "بوليجون_ويبسوكيت_ويبسوكيت_كلينت_ويب_سوكيت_كلينت_ونسوبسكريب": "polygon.websocket.websocket_client.WebSocketClient.unsubscribe",
}

POLYGON_CONSTS = {
    "بوليجون_FOREX_كلوستير": "polygon.FOREX_CLUSTER",
    "بوليجون_ريست_كلينت_REST_كلينت_افتراضي_HOST": "polygon.rest.client.RESTClient.DEFAULT_HOST",
    "بوليجون_ستوكس_كلوستير": "polygon.STOCKS_CLUSTER",
    "بوليجون_كريبتو_كلوستير": "polygon.CRYPTO_CLUSTER",
    "بوليجون_ويبسوكيت_FOREX_كلوستير": "polygon.websocket.FOREX_CLUSTER",
    "بوليجون_ويبسوكيت_ستوكس_كلوستير": "polygon.websocket.STOCKS_CLUSTER",
    "بوليجون_ويبسوكيت_كريبتو_كلوستير": "polygon.websocket.CRYPTO_CLUSTER",
    "بوليجون_ويبسوكيت_ويبسوكيت_كلينت_FOREX_كلوستير": "polygon.websocket.websocket_client.FOREX_CLUSTER",
    "بوليجون_ويبسوكيت_ويبسوكيت_كلينت_ستوكس_كلوستير": "polygon.websocket.websocket_client.STOCKS_CLUSTER",
    "بوليجون_ويبسوكيت_ويبسوكيت_كلينت_كريبتو_كلوستير": "polygon.websocket.websocket_client.CRYPTO_CLUSTER",
    "بوليجون_ويبسوكيت_ويبسوكيت_كلينت_ويب_سوكيت_كلينت_افتراضي_HOST": "polygon.websocket.websocket_client.WebSocketClient.DEFAULT_HOST",
}

IMPORT_MODULES = ['polygon', 'polygon.rest.client', 'polygon.rest.models.definitions', 'polygon.rest.models.unmarshal', 'polygon.websocket', 'polygon.websocket.websocket_client']
IMPORT_CHECK = r"(?<![\w.])(?:polygon)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

POLYGON_HELP = [
    "# polygon - بيانات بوليجون",
]

_POLYGON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _polygon_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in POLYGON_CONSTS:
        return POLYGON_CONSTS[word]
    if word in POLYGON_FUNCS:
        return POLYGON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def POLYGON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _POLYGON_TOKEN.sub(_polygon_replace, text)
