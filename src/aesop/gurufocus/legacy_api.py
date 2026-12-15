from aesop import gurufocus as gf
import pandas as pd
from dataclasses import dataclass, field


@dataclass(init=True, repr=True, eq=True)
class LegacyPriceHistory:
    """Class for Gurufocus Legacy Price History API Output"""
    token: str
    ticker: str
    ddr_list: list = field(init=False, repr=False, default=None)
    ddr_df: object = field(init=False, repr=False, default=None)


    def __post_init__(self):
        self.ddr_list = self._guru_api()
        self.ddr_df = self._raw_df()


    def _guru_api(self):

        url = f'https://api.gurufocus.com/public/user/{self.token}/stock/{self.ticker}/price'

        api_call = gf.legacy_api_get(url, ticker=self.ticker, timeout=10)
        return api_call


    def _raw_df(self):
        raw_list = self.ddr_list
        df = pd.DataFrame(raw_list, columns=["Date", "SharePrice"])
        df["Date"] = pd.to_datetime(df["Date"], format="%m-%d-%Y").dt.strftime("%Y-%m-%d")

        return df




@dataclass(init=True, repr=True, eq=True)
class LegacyDividendHistory:
    """Class for Gurufocus Dividend History Output"""
    token: str
    ticker: str
    ddr_list: list = field(init=False, repr=False, default=None)
    ddr_df: object = field(init=False, repr=False, default=None)


    def __post_init__(self):
        self.ddr_list = self._guru_api()
        self.ddr_df = self._raw_df()


    def _guru_api(self):
        url = f'https://api.gurufocus.com/public/user/{self.token}/stock/{self.ticker}/dividend'

        api_call = gf.legacy_api_get(url, ticker=self.ticker, timeout=10)
        return api_call


    def _raw_df(self):
        raw_list = self.ddr_list
        df = pd.DataFrame(raw_list)

        return df




@dataclass(init=True, repr=True, eq=True)
class LegacyFinancialHistory:
    """Class for Gurufocus Legacy Financial History API Output"""
    token: str
    ticker: str
    ddr_dict: dict = field(init=False, repr=False, default=None)
    ddr_fin_parameters_dict: dict = field(init=False, repr=False, default=None)
    ddr_fin_annuals_dict: dict = field(init=False, repr=False, default=None)
    ddr_fin_quarterly_dict: dict = field(init=False, repr=False, default=None)
    ddr_fin_annuals_df: object = field(init=False, repr=False, default=None)
    ddr_fin_quarterly_df: object = field(init=False, repr=False, default=None)


    def __post_init__(self):
        self.ddr_dict = self._guru_api()
        self.ddr_fin_parameters_dict = self._fin_parameters()
        self.ddr_fin_annuals_dict = self._fin_annuals()
        self.ddr_fin_quarterly_dict = self._fin_quarterly()
        self.ddr_fin_annuals_df = self._fin_annuals_df()
        self.ddr_fin_quarterly_df = self._fin_quarterly_df()


    def _guru_api(self):

        url = f'https://api.gurufocus.com/public/user/{self.token}/stock/{self.ticker}/financials'

        api_call = gf.legacy_api_get(url, ticker=self.ticker, timeout=10)
        return api_call


    def _fin_parameters(self):
        data = self.ddr_dict['financials']['financial_template_parameters']
        df = pd.DataFrame([data])
        return df


    def _fin_annuals(self):
        data = self.ddr_dict['financials']['annuals']
        return data


    def _fin_quarterly(self):
        data = self.ddr_dict['financials']['quarterly']

        return data


    def _fin_annuals_df(self):
        data = self.ddr_fin_annuals_dict
        df_0 = pd.DataFrame()
        df_1 = pd.json_normalize(data)

        for item, value in df_1.items():
            series_explode = pd.Series(value, name=item).explode(ignore_index=True)
            df_0 = pd.concat([df_0, series_explode.to_frame()], axis=1)

        return df_0


    def _fin_quarterly_df(self):
        data = self.ddr_fin_quarterly_dict
        df_0 = pd.DataFrame()
        df_1 = pd.json_normalize(data)

        for item, value in df_1.items():
            series_explode = pd.Series(value, name=item).explode(ignore_index=True)
            df_0 = pd.concat([df_0, series_explode.to_frame()], axis=1)

        return df_0




@dataclass(init=True, repr=True, eq=True)
class LegacyAnalystEstimates:
    """Class for Gurufocus Legacy Analyst Estimates Output"""
    token: str
    ticker: str
    ddr_dict: dict = field(init=False, repr=False, default=None)

    def __post_init__(self):
        self.ddr_dict = self._guru_api()


    def _guru_api(self):

        url = f'https://api.gurufocus.com/public/user/{self.token}/stock/{self.ticker}/analyst_estimate'

        api_call = gf.legacy_api_get(url, ticker=self.ticker, timeout=10)
        return api_call




@dataclass(init=True, repr=True, eq=True)
class LegacyStockSummary:
    """Class for Gurufocus Legacy Stock Summary Output"""
    token: str
    ticker: str
    ddr_dict: dict = field(init=False, repr=False, default=None)


    def __post_init__(self):
        self.ddr_dict = self._guru_api()


    def _guru_api(self):

        url = f'https://api.gurufocus.com/public/user/{self.token}/stock/{self.ticker}/summary'

        api_call = gf.legacy_api_get(url, ticker=self.ticker, timeout=10)
        return api_call




@dataclass(init=True, repr=True, eq=True)
class LegacyOperatingData:
    """Class for Gurufocus Operating Data Output"""
    token: str
    ticker: str
    ddr_dict: dict = field(init=False, repr=False, default=None)

    def __post_init__(self):
        self.ddr_dict = self._guru_api()


    def _guru_api(self):

        url = f'https://api.gurufocus.com/public/user/{self.token}/stock/{self.ticker}/operating_data'

        api_call = gf.legacy_api_get(url, ticker=self.ticker, timeout=10)
        return api_call


