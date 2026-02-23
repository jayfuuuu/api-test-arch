import json

import pytest

from api.i_sport.constant import ERROR_CODE
from api.i_sport.i_sport_api import ISportAPI
from db.i_sport.i_sport_sql import ISportSQL
from utils.time import Time


class TestCase:

    test_data = json.load(open('./test_data/i_sport/data_i_sport.json'))

    @pytest.mark.parametrize("data", test_data, ids=["get_taipei_activities", "get_taichung_activities"])
    def test_get_activities(self, data: dict, i_sport_api: ISportAPI, i_sport_db: ISportSQL):
        # Data
        init, request, test = data['init'], data['request'], data['test']
        time_format = "%Y%m%d"
        begin_date = Time.relative_time(years=-1911, days=request['offset_days'])
        end_data = Time.relative_time(time=begin_date, days=request['range_days'])
        # Request
        response = i_sport_api.get_activity_list(
            county=request['country'],
            activity_kind=request['activity_kind'],
            activity_date_begin=begin_date.strftime(time_format)[1:],
            activity_date_end=end_data.strftime(time_format)[1:],
            paging=bool(request['paging'])
        )
        # Test
        if test['error_code'] == ERROR_CODE.SUCCESS:
            assert response['errorCode'] == test['error_code']
            assert response['totalCount'] == len(response['data'])
            for events in response['data']:
                assert events['activityKind'] in test['kind']
                assert events['activityCounty'] == test['country']

            for resp in response['data']:
                activity = i_sport_db.get_activity_by_no(activity_no=resp['activityNo'])
                assert activity['activity_name'] == resp['activityName']
                assert activity['activity_kind'] == resp['activityKind']
                assert activity['activity_county'] == resp['activityCounty']
