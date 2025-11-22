import os
import shutil

# Base directory
BASE_DIR = r"d:\dev\blog\2_Content"
LOCAL_INFO_DIR = os.path.join(BASE_DIR, "Local_Info")
GUIDE_DIR = os.path.join(BASE_DIR, "Real_Estate_Guide")
import os
import shutil

# Base directory
BASE_DIR = r"d:\dev\blog\2_Content"
LOCAL_INFO_DIR = os.path.join(BASE_DIR, "Local_Info")
GUIDE_DIR = os.path.join(BASE_DIR, "Real_Estate_Guide")
IMAGE_DIR = r"d:\dev\blog\4_Preview" # Images are here

# Ensure directories exist
os.makedirs(LOCAL_INFO_DIR, exist_ok=True)
os.makedirs(GUIDE_DIR, exist_ok=True)

# HTML Template (Enhanced Style)
HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        body {{ font-family: 'Nanum Gothic', sans-serif; background-color: #f2f4f7; margin: 0; padding: 20px; display: flex; justify-content: center; }}
        .blog-container {{ width: 966px; background-color: white; box-shadow: 0 0 10px rgba(0,0,0,0.1); padding: 50px; box-sizing: border-box; }}
        .post-header {{ margin-bottom: 40px; border-bottom: 1px solid #ebebeb; padding-bottom: 20px; }}
        .category {{ color: #00c73c; font-size: 13px; font-weight: bold; margin-bottom: 10px; }}
        .post-title {{ font-size: 28px; font-weight: bold; color: #333; margin: 0; line-height: 1.4; }}
        .post-info {{ font-size: 13px; color: #888; margin-top: 10px; }}
        .post-content {{ font-size: 16px; line-height: 1.8; color: #333; }}
        .post-content p {{ margin-bottom: 20px; word-break: keep-all; }}
        .post-content img {{ max-width: 100%; height: auto; display: block; margin: 30px auto; border-radius: 8px; box-shadow: 0 4px 10px rgba(0,0,0,0.1); }}
        .quote-box {{ border-left: 4px solid #00c73c; padding: 20px; background-color: #f0fcf4; margin: 30px 0; font-weight: bold; color: #2c3e50; }}
        .info-box {{ background-color: #fff8e1; border: 1px solid #ffecb3; padding: 20px; margin: 25px 0; border-radius: 8px; font-size: 15px; }}
        .info-box strong {{ color: #ff6f00; display: block; margin-bottom: 10px; font-size: 18px; }}
        .tip-box {{ background-color: #e3f2fd; border: 1px solid #bbdefb; padding: 15px; margin: 20px 0; border-radius: 8px; }}
        .contact-box {{ background-color: #f8f9fa; border: 2px solid #e9ecef; padding: 30px; text-align: center; margin-top: 60px; border-radius: 12px; }}
        .contact-box strong {{ font-size: 22px; color: #0068c3; }}
        hr {{ border: 0; height: 1px; background: #ddd; margin: 40px 0; }}
    </style>
</head>
<body>
    <div class="blog-container">
        <div class="post-header">
            <div class="category">{category}</div>
            <h1 class="post-title">{title}</h1>
            <div class="post-info"><span>2024. 5. 22.</span> &middot; <span>양지지킴이</span></div>
        </div>
        <div class="post-content">
            {image_tag}
            {content}
            <hr>
            <div class="contact-box">
                <p>🏡 <strong>양지면 전원주택/토지 전문</strong></p>
                <p>고객님의 소중한 자산, 정직하게 중개합니다.</p>
                <br>
                <strong>[부동산명] 010-XXXX-XXXX</strong><br>
                <span style="font-size: 14px; color: #666;">경기도 용인시 처인구 양지면 XXX로 XX</span>
            </div>
        </div>
    </div>
</body>
</html>"""

# Image Mapping (Using available images)
# Available: 
# - yangji_landscape_intro.png (New)
# - pork_bulgogi_grill.png (New)
# - modern_country_house_exterior.png (Existing)
# - bright_living_room.png (Existing)
# - terrace_forest_view.png (Existing)

# Data for Local Info (Remastered)
local_info_posts = [
    {
        "filename": "post_01_intro.html",
        "title": "용인 양지면, 왜 다들 '전원생활의 성지'라고 할까요? (입지 완벽 분석)",
        "image": "yangji_landscape_intro.png",
        "content": """<p>안녕하세요! 양지면의 숨은 매력을 쏙쏙 찾아드리는 <strong>양지지킴이</strong>입니다.</p>
        <p>요즘 "서울 떠나서 마당 있는 집 살고 싶다"는 분들 상담이 부쩍 늘었는데요. 제가 항상 1순위로 추천드리는 곳이 바로 이곳, <strong>용인 양지면</strong>입니다.</p>
        <div class="quote-box">"강남 40분 컷, 그런데 창밖은 숲뷰?"</div>
        <p>양지면의 가장 큰 무기는 바로 <strong>'교통'</strong>입니다. 영동고속도로 양지IC가 코앞이라 강남, 판교 출퇴근이 현실적으로 가능하죠. 여기에 제2경부고속도로(세종-포천)까지 뚫리면? 송파까지 30분대입니다. 이건 정말 엄청난 메리트죠.</p>
        <p>하지만 교통만 좋다고 전원생활 하나요? 아닙니다. 양지면은 <strong>'은이성지'</strong>를 품은 명당이자, <strong>'양지파인리조트'</strong>가 있는 레저의 도시이기도 합니다. 삭막한 아파트 숲이 아니라, 진짜 숲내음을 맡으며 살 수 있는 곳. 그게 바로 양지면입니다.</p>"""
    },
    {
        "filename": "post_02_food_bulgogi.html",
        "title": "[양지 찐맛집] '양지석쇠불고기' 웨이팅 뚫고 다녀온 솔직 후기 (메뉴 추천)",
        "image": "pork_bulgogi_grill.png",
        "content": """<p>양지면 주민이라면 모르는 사람이 없는 그곳! 허영만 화백도 반하고 갔다는 <strong>'양지석쇠불고기'</strong>에 다녀왔습니다.</p>
        <p>점심시간에 가면 웨이팅은 기본인데요. 가게 문을 열자마자 확 풍기는 숯불 향에 벌써부터 군침이 돕니다.</p>
        <div class="info-box">
            <strong>📋 2024 최신 메뉴판 & 가격</strong>
            <ul>
                <li><strong>석쇠돼지불고기 (2인 이상)</strong>: 12,000원 (★강추)</li>
                <li><strong>석쇠매운오징어 (2인 이상)</strong>: 13,000원 (★별미)</li>
                <li>김치찌개: 10,000원</li>
            </ul>
        </div>
        <p><strong>💡 맛있게 먹는 꿀팁!</strong><br>
        여기는 무조건 <strong>'돼지불고기 + 오징어'</strong> 조합으로 시키셔야 합니다. 달짝지근한 불고기 한 점에 매콤~한 오징어 하나 얹어서 상추쌈 싸 먹으면? 게임 끝입니다. 불향이 입안 가득 퍼지는데, "아, 이래서 줄 서는구나" 싶으실 거예요.</p>
        <div class="tip-box">
            <strong>🚗 주차 정보</strong><br>
            가게 앞에 전용 주차장이 꽤 넓게 있어서 주차 걱정은 크게 안 하셔도 됩니다. 단, 점심 피크타임(12시~1시)은 피해서 가시는 걸 추천드려요!
        </div>"""
    },
    {
        "filename": "post_03_food_grandma.html",
        "title": "[양지 맛집] 할머니 집밥 생각날 땐? 블루리본 맛집 '외할머니집'",
        "image": "yangji_landscape_intro.png", # Placeholder (Generic Vibe)
        "content": """<p>매일 자극적인 배달 음식에 지치셨다면, 오늘 점심은 속 편한 <strong>'청국장'</strong> 어떠세요?</p>
        <p>양지IC 근처에 있는 <strong>'외할머니집'</strong>은 이름 그대로 할머니가 차려주신 밥상 같은 곳입니다. 무려 <strong>블루리본 서베이</strong>에 수록된 찐 맛집이죠.</p>
        <div class="quote-box">"냄새 안 나는 구수한 청국장의 정석"</div>
        <p>이 집 청국장은 100% 국산 콩으로 직접 띄워서 만드는데, 신기하게도 옷에 냄새가 많이 배지 않으면서 맛은 엄청 진하고 구수합니다. 뚝배기에 보글보글 끓여 나오는 청국장을 밥에 슥슥 비벼서, 제철 나물 반찬이랑 먹으면 보약이 따로 없습니다.</p>
        <p><strong>추천 메뉴:</strong> 청국장(13,000원)은 기본이고, 여럿이 가시면 <strong>도토리묵무침</strong>이나 <strong>손두부</strong>도 꼭 곁들여 보세요. 막걸리 한 잔 생각나실 겁니다. ^^</p>"""
    },
    {
        "filename": "post_04_cafe_lime.html",
        "title": "[양지 카페] 불멍 가능한 4000평 대형 카페 '라임그라스' (밤에 더 예뻐요)",
        "image": "terrace_forest_view.png", # Reusing terrace image
        "content": """<p>양지면에 이렇게 힙한 카페가 생겼다는 거, 알고 계셨나요? 바로 <strong>'라임그라스'</strong>입니다.</p>
        <p>여기는 단순한 카페가 아니라 거의 '테마파크' 수준입니다. 야외 정원만 4,000평이라니 말 다 했죠.</p>
        <div class="info-box">
            <strong>🔥 라임그라스의 하이라이트: 불멍존</strong>
            <p>저녁 5시부터 야외 화로에 장작을 피워줍니다. 캠핑 의자에 앉아서 타닥타닥 타는 장작불 보고 있으면 힐링 그 자체! (마시멜로 구워 먹기 가능)</p>
        </div>
        <p><strong>☕ 메뉴 추천:</strong><br>
        시그니처인 <strong>'흑임자라떼'</strong>는 고소함의 끝판왕이고요. 베이커리 카페답게 빵 종류도 엄청 많은데, 늦게 가면 인기 빵은 다 팔리고 없으니 서두르세요!</p>
        <p>주말 데이트나 아이들 데리고 가기 딱 좋은 곳입니다. 밤에 조명 켜지면 사진도 정말 잘 나오니 인생샷 건져오세요!</p>"""
    },
    {
        "filename": "post_05_cafe_hemingway.html",
        "title": "[양지 핫플] 압도적 스케일! '헤밍웨이 베이커리 카페' (미디어아트 & 다이닝)",
        "image": "modern_country_house_exterior.png", # Reusing exterior
        "content": """<p>양지IC 지나다 보면 "와, 저 큰 건물은 뭐지?" 하고 보신 적 있으실 거예요. 바로 <strong>'헤밍웨이 베이커리 카페 다이닝'</strong>입니다.</p>
        <p>일단 들어가면 층고가 어마어마하게 높아서 가슴이 뻥 뚫리는 기분입니다. 2층으로 올라가면 벽면 가득 <strong>미디어아트(빛의 소리)</strong>가 펼쳐지는데, 여기가 바로 포토존입니다.</p>
        <div class="tip-box">
            <strong>🍝 꿀팁: 식사하면 커피가 공짜?</strong><br>
            여기서 파스타나 스테이크 같은 다이닝 메뉴를 시키면 <strong>아메리카노 1잔이 무료</strong>입니다! (개이득)<br>
            빵만 드시지 말고 브런치 즐기러 가시는 것도 추천드려요.
        </div>
        <p>주차장도 운동장만큼 넓어서 주차 스트레스 1도 없습니다. 가족 모임이나 단체로 가기에 이만한 곳이 없죠.</p>"""
    },
    {
        "filename": "post_06_traffic_highway.html",
        "title": "서울-세종 고속도로 개통! 양지면, 이제 '강남 옆세권' 됩니다",
        "image": "yangji_landscape_intro.png",
        "content": """<p>부동산은 첫째도 입지, 둘째도 입지, 셋째는 <strong>'교통 호재'</strong>죠.</p>
        <p>양지면 부동산 시장을 뜨겁게 달구고 있는 <strong>세종-포천 고속도로(제2경부고속도로)</strong>! 드디어 구리~안성 구간이 <strong>2025년 1월 1일</strong> 개통되었습니다.</p>
        <div class="info-box">
            <strong>🚀 무엇이 달라지나요?</strong>
            <ul>
                <li>기존 경부/중부고속도로 혼잡 완화</li>
                <li><strong>동용인IC(가칭) 2029년 개통 예정</strong> (양지면 직접 수혜!)</li>
                <li>서울 강동/송파까지 <strong>30분대 주파</strong> 가능</li>
            </ul>
        </div>
        <p>동용인IC가 뚫리면 양지면에서 고속도로 올리자마자 서울입니다. 지금이 저평가된 양지면 땅을 선점할 마지막 기회일지도 모릅니다.</p>"""
    },
    {
        "filename": "post_07_sk_hynix.html",
        "title": "용인 반도체 클러스터 120조 투자! 양지면이 '최대 수혜지'인 진짜 이유",
        "image": "yangji_landscape_intro.png",
        "content": """<p>용인 원삼면에 들어서는 <strong>SK하이닉스 반도체 클러스터</strong>, 뉴스에서 많이 보셨죠? 120조 원이 투자되는 단군 이래 최대 사업입니다.</p>
        <p>그런데 투자 고수들은 왜 원삼면이 아니라 <strong>'양지면'</strong>을 볼까요?</p>
        <div class="quote-box">"규제는 피하고, 혜택은 누린다"</div>
        <p>원삼면은 '토지거래허가구역'으로 묶여서 땅 사고팔기가 정말 까다롭습니다. 가격도 이미 천정부지로 올랐고요.</p>
        <p>반면 <strong>양지면</strong>은 원삼면과 차로 10분 거리로 딱 붙어있으면서도 규제에서 자유롭습니다. 반도체 공장이 돌아가기 시작하면 수만 명의 근로자들이 어디서 살까요? 쾌적하고 인프라 좋은 양지면이 <strong>'직주근접 1순위'</strong>가 될 수밖에 없습니다.</p>"""
    },
    {
        "filename": "post_08_tip_lawn.html",
        "title": "[전원생활 꿀팁] 잔디 마당, 골프장처럼 관리하는 1년 스케줄표 (저장 필수)",
        "image": "modern_country_house_exterior.png",
        "content": """<p>전원주택의 로망은 푸른 잔디밭이지만, 현실은 잡초와의 전쟁이죠? 😭 초보 건축주님들을 위해 <strong>'잔디 관리 1년 캘린더'</strong>를 정리해 드립니다. 캡쳐해두고 보세요!</p>
        <div class="info-box">
            <strong>📅 잔디 관리 캘린더</strong>
            <ul>
                <li><strong>3~4월 (깨우기)</strong>: 죽은 잔디 긁어내기(스카리파잉) & 비료 주기. 이때 모래를 뿌려주면(배토) 새순이 잘 올라옵니다.</li>
                <li><strong>5~6월 (폭풍성장)</strong>: 2주에 한 번은 깎아주세요. 자주 깎을수록 잔디가 옆으로 퍼져서 빽빽해집니다.</li>
                <li><strong>7~8월 (장마철)</strong>: 배수 관리 필수! 물은 해 질 녘에 주지 말고 아침에 주세요. (병충해 예방)</li>
                <li><strong>9~10월 (월동준비)</strong>: 가을 비료 주고, 마지막 깎기는 평소보다 길게 남겨두세요.</li>
            </ul>
        </div>
        <p>처음엔 힘들어도, 맨발로 잔디 밟을 때의 그 기분! 포기할 수 없잖아요? ^^</p>"""
    },
    {
        "filename": "post_09_tip_heating.html",
        "title": "[전원생활 꿀팁] 주택은 춥다? 난방비 반으로 줄이는 현실적인 방법 3가지",
        "image": "bright_living_room.png",
        "content": """<p>"전원주택 살면 겨울에 가스비 100만 원 나온다던데..." 걱정되시죠? 단열만 잘 챙겨도 아파트만큼 따뜻하게 살 수 있습니다.</p>
        <p><strong>1. 창문이 범인이다 (단열 뽁뽁이 & 암막 커튼)</strong><br>
        유리창으로 빠져나가는 열이 생각보다 어마어마합니다. 뽁뽁이 붙이고 두꺼운 암막 커튼만 쳐도 실내 온도가 3도는 올라갑니다.</p>
        <p><strong>2. 보일러는 '외출 모드'가 정답</strong><br>
        난방비 아낀다고 보일러 껐다 켰다 하시나요? 차가워진 바닥 데우는 데 가스가 더 듭니다. 잠깐 나갈 땐 무조건 <strong>'외출 모드'</strong>나 설정 온도를 2~3도 낮춰두세요.</p>
        <p><strong>3. 보조 난방기구 활용 (코타츠, 온수매트)</strong><br>
        거실 전체를 훈훈하게 하려면 기름/가스 난로가 좋고, 잘 때는 온수매트가 효율 짱입니다. 바닥 난방에만 의존하지 마세요!</p>"""
    },
    {
        "filename": "post_10_leisure.html",
        "title": "[양지 나들이] 스키장 갔다가 성지순례? 양지파인리조트 & 은이성지 코스",
        "image": "terrace_forest_view.png",
        "content": """<p>주말에 멀리 갈 필요 있나요? 양지면은 집 앞이 관광지입니다.</p>
        <p><strong>🏂 액티비티파: 양지파인리조트</strong><br>
        겨울엔 스키랑 눈썰매, 여름엔 골프랑 야외 수영장! 사계절 내내 놀거리가 가득합니다. 특히 아이들 있는 집은 눈썰매장 연간회원권 끊으시면 뽕 뽑습니다.</p>
        <p><strong>🙏 힐링파: 은이성지</strong><br>
        김대건 신부님의 숨결이 살아있는 천주교 성지입니다. 종교가 없어도 괜찮습니다. 고즈넉한 한옥 성당과 숲길을 걷다 보면 복잡했던 머릿속이 맑아지는 기분이거든요.</p>
        <p>이번 주말엔 가족들과 양지면 나들이 어떠세요?</p>"""
    }
]

# Real Estate Guide posts (Keeping the same structure but ensuring style consistency)
guide_posts = [
    {
        "filename": "post_01_checklist.html",
        "title": "전원주택 덜컥 계약했다가 후회막심... '필수 체크리스트 3' (도로, 혐오시설)",
        "image": "",
        "content": """<p>전원주택, 겉모습만 보고 반해서 계약하시면 절대 안 됩니다. 살면서 피눈물 흘리지 않으려면 이 3가지는 꼭 확인하세요.</p>
        <div class="info-box">
            <strong>✅ 필수 체크리스트</strong>
            <ol>
                <li><strong>진입 도로 (가장 중요!)</strong>: 내 집으로 들어오는 길이 '사유지'는 아닌지 지적도를 꼭 떼보세요. 남의 땅이면 나중에 길 막히거나 통행료 내야 할 수도 있습니다.</li>
                <li><strong>혐오 시설 (축사, 고압선)</strong>: 지도 앱에는 안 나옵니다. 반드시 현장에 가서 냄새 맡아보고, 하늘 쳐다보세요. 여름철 축사 냄새는 상상을 초월합니다.</li>
                <li><strong>물 (지하수 vs 상수도)</strong>: 상수도가 들어오면 베스트! 지하수라면 수질 검사 적합 판정을 받았는지 확인해야 합니다.</li>
            </ol>
        </div>"""
    },
    {
        "filename": "post_02_registry.html",
        "title": "[부동산 상식] 등기부등본, '이것' 안 보면 보증금 날립니다 (보는 법 초간단 정리)",
        "image": "",
        "content": """<p>부동산 계약할 때 공인중개사가 등기부등본 보여주죠? 까만 건 글씨고 하얀 건 종이... 하고 멍하니 계시면 안 됩니다.</p>
        <p>딱 3가지만 기억하세요!</p>
        <p><strong>1. 표제부 (집의 신분증)</strong>: 주소가 내가 본 집이랑 맞는지 확인하세요.</p>
        <p><strong>2. 갑구 (주인 확인)</strong>: 소유자가 누구인지 나옵니다. 계약하러 온 사람이랑 신분증 대조 필수! (대리인이 왔다면 위임장, 인감증명서 꼭 확인)</p>
        <p><strong>3. 을구 (빚 확인)</strong>: 여기가 핵심입니다. <strong>'근저당권'</strong>이 얼마나 잡혀 있는지 보세요. 집값 대비 빚이 너무 많으면(보통 70% 이상) 위험합니다.</p>"""
    },
    {
        "filename": "post_03_tax_acquisition.html",
        "title": "전원주택 취득세, 아파트랑 다릅니다! (토지 먼저 사면 4.6%?)",
        "image": "",
        "content": """<p>"집 샀으니까 취득세 1% 내면 되겠지?" 하셨다간 큰코다칩니다.</p>
        <p>다 지어진 주택을 사면 아파트랑 똑같이 1~3%지만, <strong>'땅(토지)'을 먼저 사서 집을 짓는 경우</strong>는 다릅니다.</p>
        <div class="tip-box">
            <strong>💰 토지 취득세율</strong><br>
            - 농지(전, 답, 과수원): 3.4%<br>
            - 농지 외(임야, 대지 등): 4.6%
        </div>
        <p>생각보다 세금이 세죠? 자금 계획 세우실 때 이 부분 꼭 계산에 넣으셔야 합니다.</p>"""
    },
    {
        "filename": "post_04_tax_capital_gains.html",
        "title": "시골집 샀다가 다주택자 세금 폭탄? '농어촌주택 비과세'로 해결하세요",
        "image": "modern_country_house_exterior.png",
        "content": """<p>전원주택 로망 실현하려다 기존 서울 집 팔 때 양도세 폭탄 맞을까 봐 걱정되시죠?</p>
        <p>국가에서 시골에 집 좀 사라고 만든 혜택, <strong>'농어촌주택 비과세 특례'</strong>를 활용하세요.</p>
        <p>용인시 처인구 양지면 같은 읍/면 지역의 공시가격 2억 원 이하 주택을 사서 3년 이상 보유하면, <strong>기존 집을 팔 때 '1가구 1주택'으로 쳐줍니다.</strong> 즉, 비과세 혜택을 그대로 받을 수 있다는 거죠!</p>
        <p>(단, 세부 조건이 까다로우니 매수 전 세무사 상담은 필수입니다!)</p>"""
    },
    {
        "filename": "post_05_build_step1.html",
        "title": "[건축 가이드] 땅 사서 집 짓기, 뭐부터 해야 할까? (토지 매입~설계)",
        "image": "yangji_landscape_intro.png",
        "content": """<p>내 맘에 쏙 드는 집 짓기, 첫 단추는 <strong>'좋은 땅'</strong>을 만나는 겁니다.</p>
        <p>무조건 싸다고 좋은 게 아닙니다. <strong>'성토(흙 채우기)'</strong>나 <strong>'옹벽'</strong> 공사가 많이 필요한 땅은 배보다 배꼽이 더 큽니다. (토목 공사비 폭탄 주의)</p>
        <p>땅을 샀다면 <strong>설계</strong>를 해야죠. "알아서 예쁘게 지어주세요"가 제일 위험합니다. "나는 다락방이 꼭 필요해", "주방은 거실이랑 분리해 줘"처럼 구체적인 요구사항을 적어서 건축사님을 만나세요.</p>"""
    },
    {
        "filename": "post_06_build_step2.html",
        "title": "[건축 가이드] 건축신고 vs 건축허가, 우리 집은 어디에 해당할까?",
        "image": "",
        "content": """<p>설계도면이 나왔으면 관청에 허락을 받아야겠죠?</p>
        <div class="info-box">
            <ul>
                <li><strong>건축신고</strong>: 100㎡(약 30평) 이하 소형 주택. 절차가 간단하고 비용도 적게 듭니다.</li>
                <li><strong>건축허가</strong>: 그보다 큰 주택. 절차가 복잡하고 '감리자(감독관)'를 따로 지정해야 해서 돈이 더 듭니다.</li>
            </ul>
        </div>
        <p>보통 전원주택은 30평 내외로 지어서 '신고'로 진행하는 경우가 많습니다. 실속파 건축주님들 참고하세요!</p>"""
    },
    {
        "filename": "post_07_build_step3.html",
        "title": "[건축 가이드] 드디어 착공! 기초부터 준공 청소까지 한눈에 보기",
        "image": "modern_country_house_exterior.png",
        "content": """<p>허가증 받으면 드디어 <strong>착공(공사 시작)</strong>입니다! 내 집이 올라가는 감동적인 순간이죠.</p>
        <p><strong>🏗 공사 순서</strong><br>
        1. <strong>기초 공사</strong>: 바닥 콘크리트 타설 (튼튼한 하체 만들기)<br>
        2. <strong>골조 공사</strong>: 기둥과 벽 세우기 (집의 뼈대)<br>
        3. <strong>외장/지붕</strong>: 벽돌 붙이고 지붕 덮기 (옷 입히기)<br>
        4. <strong>내장/인테리어</strong>: 도배, 장판, 싱크대 등 (화장하기)</p>
        <p>다 지으면 시청에서 나와서 검사하고 <strong>'사용승인(준공)'</strong> 도장을 찍어줍니다. 이제 등기 내고 이사 가면 끝!</p>"""
    },
    {
        "filename": "post_08_maintenance.html",
        "title": "전원주택은 관리 지옥? 3가지만 알면 아파트만큼 편합니다",
        "image": "terrace_forest_view.png",
        "content": """<p>"전원주택 가면 일만 하다 늙는다"는 말, 겁먹지 마세요. 요령만 알면 됩니다.</p>
        <p><strong>1. 데크 관리 (오일스테인)</strong><br>
        나무 데크는 1~2년에 한 번씩 오일스테인을 발라줘야 안 썩습니다. 날 좋은 봄가을에 운동 삼아 쓱쓱 발라주세요.</p>
        <p><strong>2. 물홈통 청소 (가을 필수)</strong><br>
        낙엽이 지붕 물홈통을 막으면 비 샙니다. 늦가을에 한 번만 뚫어주세요.</p>
        <p><strong>3. 잡초는 '제초매트'로 방어</strong><br>
        텃밭이나 안 쓰는 땅에는 검은색 제초매트를 덮어두세요. 잡초가 못 올라옵니다. (농약 칠 필요 없음!)</p>"""
    },
    {
        "filename": "post_09_rent_caution.html",
        "title": "시골집 전세/월세 구할 때, '미등기 주택' 계약해도 될까요?",
        "image": "",
        "content": """<p>살아보고 땅 사려고 전세 먼저 찾는 분들 많으시죠? 그런데 시골엔 등기부등본이 없는 <strong>'미등기 주택'</strong>이 꽤 많습니다.</p>
        <p><strong>결론부터 말하면: 계약해도 됩니다. 단, 조건이 있습니다.</strong></p>
        <p>실제로 주거용으로 쓰고 있고, <strong>전입신고 + 확정일자</strong>를 받을 수 있다면 주택임대차보호법의 보호를 받습니다. 하지만 대출이 안 될 수 있고, 나중에 경매 넘어가면 골치 아플 수 있으니 웬만하면 등기 있는 집을 권해드립니다.</p>"""
    },
    {
        "filename": "post_10_blind_land.html",
        "title": "길 없는 땅 '맹지', 싸다고 덜컥 샀다간... (토지사용승낙서의 비밀)",
        "image": "yangji_landscape_intro.png",
        "content": """<p>경치 좋고 가격도 싼데 길이 없다? 그게 바로 <strong>'맹지(Blind Land)'</strong>입니다.</p>
        <p>맹지에는 원칙적으로 집을 못 짓습니다. 건축 허가가 안 나거든요.</p>
        <p>유일한 탈출구는 진입로 땅주인한테 <strong>'토지사용승낙서'</strong>를 받는 건데... 이게 쉽지 않습니다. "내 땅 밟고 지나가라"고 공짜로 해줄 천사는 없거든요. 과도한 사용료를 요구할 수도 있고요.</p>
        <p>초보자라면 맹지는 쳐다보지도 않는 게 정신건강에 좋습니다. ^^;</p>"""
    }
]

def create_posts(directory, posts, category_name):
    for post in posts:
        file_path = os.path.join(directory, post['filename'])
        
        image_tag = ""
        if post.get('image'):
            # Copy image to the directory if it exists in IMAGE_DIR
            src_image_path = os.path.join(IMAGE_DIR, post['image'])
            dst_image_path = os.path.join(directory, post['image'])
            
            # Check if source exists
            if os.path.exists(src_image_path):
                shutil.copy2(src_image_path, dst_image_path)
                image_tag = f'<img src="{post["image"]}" alt="{post["title"]}">'
            else:
                # Fallback logic if specific image is missing but others exist
                print(f"Warning: Image not found {src_image_path}")
                # Try to use a generic one if the specific one fails? 
                # For now, just leave it empty or use a placeholder text in HTML if needed.
        
        html_content = HTML_TEMPLATE.format(
            category=category_name,
            title=post['title'],
            content=post['content'],
            image_tag=image_tag
        )
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        print(f"Created (Remastered): {file_path}")

# Generate files
print("Generating Local Info posts (Remastered)...")
create_posts(LOCAL_INFO_DIR, local_info_posts, "양지면 라이프")

print("\nGenerating Real Estate Guide posts (Remastered)...")
create_posts(GUIDE_DIR, guide_posts, "부동산 가이드")

print("\nAll 20 posts remastered successfully!")
