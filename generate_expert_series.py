import os
import shutil

# Base directory
BASE_DIR = r"d:\dev\blog\2_Content"
EXPERT_SERIES_DIR = os.path.join(BASE_DIR, "Expert_Series")
IMAGE_DIR = r"d:\dev\blog\4_Preview"

# Ensure directory exists
os.makedirs(EXPERT_SERIES_DIR, exist_ok=True)

# HTML Template (Expert Column Style)
HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        body {{ font-family: 'Nanum Gothic', 'Noto Sans KR', sans-serif; background-color: #f4f4f4; margin: 0; padding: 20px; display: flex; justify-content: center; }}
        .blog-container {{ width: 966px; background-color: white; box-shadow: 0 2px 15px rgba(0,0,0,0.05); padding: 60px; box-sizing: border-box; }}
        .series-header {{ background-color: #2c3e50; color: white; padding: 10px 20px; display: inline-block; font-size: 14px; font-weight: bold; border-radius: 4px; margin-bottom: 20px; }}
        .post-title {{ font-size: 32px; font-weight: 800; color: #1a1a1a; margin: 0 0 10px 0; line-height: 1.4; letter-spacing: -0.5px; }}
        .post-subtitle {{ font-size: 18px; color: #555; margin-bottom: 40px; font-weight: 500; }}
        .author-info {{ display: flex; align-items: center; border-bottom: 1px solid #eee; padding-bottom: 20px; margin-bottom: 40px; }}
        .author-info img {{ width: 50px; height: 50px; border-radius: 50%; margin-right: 15px; background-color: #ddd; }}
        .author-text {{ font-size: 14px; color: #666; }}
        .post-content {{ font-size: 17px; line-height: 1.9; color: #333; }}
        .post-content h2 {{ font-size: 24px; color: #0068c3; border-bottom: 2px solid #0068c3; padding-bottom: 10px; margin-top: 50px; margin-bottom: 25px; }}
        .post-content h3 {{ font-size: 20px; color: #333; margin-top: 30px; margin-bottom: 15px; font-weight: bold; }}
        .post-content p {{ margin-bottom: 20px; word-break: keep-all; }}
        .post-content img {{ max-width: 100%; height: auto; display: block; margin: 40px auto; border-radius: 4px; border: 1px solid #eee; }}
        .highlight-box {{ background-color: #f0f7ff; border-left: 5px solid #0068c3; padding: 25px; margin: 30px 0; }}
        .check-list {{ background-color: #fffbf0; border: 1px solid #ffeeba; padding: 25px; margin: 30px 0; border-radius: 8px; }}
        .check-list li {{ list-style: none; margin-bottom: 10px; padding-left: 20px; position: relative; }}
        .check-list li:before {{ content: '✔'; position: absolute; left: 0; color: #ff9800; font-weight: bold; }}
        .expert-tip {{ background-color: #2c3e50; color: white; padding: 30px; margin-top: 60px; border-radius: 8px; }}
        .expert-tip strong {{ color: #ffca28; font-size: 18px; display: block; margin-bottom: 15px; }}
        .nav-links {{ display: flex; justify-content: space-between; margin-top: 50px; padding-top: 30px; border-top: 1px solid #eee; }}
        .nav-links a {{ text-decoration: none; color: #555; font-weight: bold; font-size: 15px; }}
        .nav-links a:hover {{ color: #0068c3; }}
    </style>
</head>
<body>
    <div class="blog-container">
        <div class="series-header">양지면 전원주택 A to Z - Expert Series {ep_num}</div>
        <h1 class="post-title">{title}</h1>
        <div class="post-subtitle">{subtitle}</div>
        
        <div class="author-info">
            <!-- Placeholder for profile image -->
            <div style="width: 50px; height: 50px; background-color: #eee; border-radius: 50%; margin-right: 15px; display: flex; align-items: center; justify-content: center; font-weight: bold; color: #aaa;">Pro</div>
            <div class="author-text">
                <strong>양지 부동산 전문가</strong><br>
                정직한 분석, 확실한 가치 투자
            </div>
        </div>

        <div class="post-content">
            {content}
            
            <div class="expert-tip">
                <strong>💡 전문가의 한마디</strong>
                {expert_tip}
            </div>
        </div>

        <div class="nav-links">
            {prev_link}
            {next_link}
        </div>
    </div>
</body>
</html>"""

# Series Data
series_posts = [
    {
        "filename": "ep01_reality.html",
        "ep_num": "Ep.01",
        "title": "전원생활, 환상과 현실의 차이 (feat. 벌레, 난방비, 외로움)",
        "subtitle": "무작정 내려오면 100% 후회합니다. 현실적인 체크리스트.",
        "content": """
        <p>안녕하세요. 양지면 부동산 전문가입니다. 오늘은 조금 불편한 진실을 이야기해보려 합니다.</p>
        <p>TV 속 연예인들의 화려한 전원생활을 보고 "나도 저렇게 살고 싶다"며 무작정 내려오시는 분들이 계십니다. 하지만 <strong>준비 없는 전원생활은 '로망'이 아니라 '고생'이 될 수 있습니다.</strong></p>
        
        <h2>1. 벌레와의 전쟁, 각오하셨나요?</h2>
        <p>아파트 15층에서는 볼 수 없었던 온갖 생명체들과 마주하게 됩니다. 여름철 모기는 기본이고, 돈벌레, 지네, 거미... 자연과 가깝다는 건 벌레와도 가깝다는 뜻입니다. 방역 업체를 부르거나, 스스로 해충 박사가 되어야 합니다.</p>
        
        <h2>2. 관리비 고지서의 충격</h2>
        <p>아파트는 위아래 집이 단열재 역할을 해주지만, 전원주택은 사방이 외기에 노출되어 있습니다. 단열이 부실한 구옥을 덜컥 샀다가는 겨울철 난방비만 50~100만 원이 나올 수 있습니다. LPG 가스통을 배달시켜 쓰는 불편함도 감수해야 할 수 있고요.</p>

        <div class="check-list">
            <strong>🛑 전원생활 비추천 유형</strong>
            <ul>
                <li>벌레만 보면 기절할 듯 놀라시는 분</li>
                <li>밤에 너무 조용하고 어두운 게 무서우신 분</li>
                <li>편의점, 병원이 걸어서 5분 거리에 있어야 하는 분</li>
                <li>잔디 깎고 눈 치우는 노동이 귀찮으신 분</li>
            </ul>
        </div>
        
        <p>하지만 이 모든 불편함을 감수하고도 전원생활을 선택하는 이유는 명확합니다. <strong>층간소음 없는 자유, 내 마당에서 피우는 바비큐, 아이들이 맘껏 뛰어노는 환경.</strong> 이 가치를 아는 분들에게 양지면은 최고의 선택지가 될 것입니다.</p>
        """,
        "expert_tip": "처음부터 집을 짓거나 매수하기보다는, 1년 정도 '전세'나 '연세'로 살아보시는 것을 추천합니다. 사계절을 겪어봐야 내가 전원생활에 맞는 사람인지 알 수 있습니다."
    },
    {
        "filename": "ep02_1_traffic.html",
        "ep_num": "Ep.02-1",
        "title": "용인 양지면, 서울 30분대 진입의 비밀 (도로망 완전 정복)",
        "subtitle": "제2경부고속도로 개통과 동용인IC의 파급 효과 분석",
        "content": """
        <p>부동산의 가치는 첫째도 입지, 둘째도 입지입니다. 그리고 그 입지를 결정하는 핵심은 바로 <strong>'도로'</strong>입니다.</p>
        <p>용인 양지면이 최근 주목받는 이유는 명확합니다. 서울 강남, 송파 접근성이 획기적으로 개선되고 있기 때문입니다.</p>

        <h2>1. 세종-포천 고속도로 (제2경부) 개통</h2>
        <p><strong>2025년 1월 1일</strong>, 구리~안성 구간이 드디어 개통되었습니다. 이 고속도로는 경부고속도로와 중부고속도로의 혼잡을 분산시키는 대동맥 역할을 합니다.</p>
        <div class="highlight-box">
            <strong>🚀 핵심 포인트: 동용인IC (예정)</strong><br>
            양지면 송문리 일원에 신설되는 <strong>동용인IC</strong>가 2029년 개통되면, 양지면에서 고속도로를 타고 서울 강동, 송파까지 <strong>30분대</strong>에 진입이 가능해집니다. 이는 단순한 시간 단축을 넘어, 양지면이 '서울 생활권'으로 편입됨을 의미합니다.
        </div>

        <h2>2. 영동고속도로 양지IC</h2>
        <p>기존의 양지IC는 영동고속도로를 통해 판교, 분당, 강남으로 이어지는 핵심 관문입니다. 출퇴근 시간에는 다소 정체가 있지만, <strong>양지IC 구조 개선 사업</strong>과 주변 도로 확장이 진행 중이라 흐름은 더욱 좋아질 전망입니다.</p>

        <h2>3. 국도 42호선 & 17호선</h2>
        <p>용인 시내와 이천을 잇는 42번 국도, 진천/안성으로 이어지는 17번 국도가 교차하는 곳이 바로 양지면입니다. 국도 42호선 대체 우회도로가 개통되면서 수원신갈IC까지의 이동 시간이 획기적으로 줄어들었습니다.</p>
        
        <p><strong>[지도 첨부 권장]</strong>: 네이버 지도에서 '동용인IC 예정지(송문리)'와 '양지IC' 위치를 캡처해서 여기에 넣으시면 독자들의 이해가 훨씬 빠를 것입니다.</p>
        """,
        "expert_tip": "도로가 뚫리는 곳 주변의 땅값은 거짓말을 하지 않습니다. 동용인IC 예정지 반경 5km 이내의 토지는 지금이 가장 저렴할 때일 수 있습니다."
    },
    {
        "filename": "ep02_2_future.html",
        "ep_num": "Ep.02-2",
        "title": "SK하이닉스 120조 투자의 나비효과, 왜 양지면인가? (심층 분석)",
        "subtitle": "단순한 기대감을 넘어선 '확정된 미래'를 데이터로 분석합니다.",
        "content": """
        <p>부동산 투자는 '카더라' 통신이 아닌, <strong>객관적인 데이터</strong>와 <strong>확정된 계획</strong>에 근거해야 합니다. SK하이닉스 용인 반도체 클러스터가 가져올 파급효과를 구체적인 수치로 분석해 드립니다.</p>

        <h2>1. 경제적 파급효과: 상상을 초월하는 숫자들</h2>
        <p>용인 반도체 클러스터(원삼면)는 단순한 공장이 아닙니다. 여의도 면적의 1.4배인 126만 평 부지에 120조 원이 투입되는 국가적 프로젝트입니다.</p>
        <div class="highlight-box">
            <strong>📊 핵심 경제 지표 (추산)</strong><br>
            <ul>
                <li><strong>생산 유발 효과</strong>: 약 188조 원 (SK하이닉스 단독)</li>
                <li><strong>부가가치 창출</strong>: 약 188조 원</li>
                <li><strong>직/간접 고용 유발</strong>: 약 37만 명 (건설 인력 포함 시 연인원 300만 명)</li>
                <li><strong>상주 근무 인력</strong>: 약 3만 명 (협력업체 포함)</li>
            </ul>
        </div>
        <p>이 3만 명의 고소득 근로자와 가족들이 어디에 살까요? 이것이 우리가 양지면을 주목해야 하는 첫 번째 이유입니다.</p>

        <h2>2. 왜 원삼면이 아닌 양지면인가? (규제의 역설)</h2>
        <p>많은 분들이 "공장이 들어오는 원삼면 땅을 사야 하는 것 아니냐"고 묻습니다. 하지만 투자 관점에서는 신중해야 합니다.</p>
        <ul>
            <li><strong>원삼면</strong>: 전 지역이 <strong>'토지거래허가구역'</strong>으로 묶여 있습니다. 실거주 목적이 아니면 매수 자체가 불가능하며, 대출 규제도 강력합니다. 이미 지가도 평당 1,000만 원을 호가할 정도로 급등했습니다.</li>
            <li><strong>양지면</strong>: 원삼면과 <strong>차량 10분 거리</strong>(약 6~8km)에 접해 있으면서도, <strong>비규제지역</strong>입니다. 전매 제한이나 실거주 의무가 없어 투자 진입 장벽이 낮습니다.</li>
        </ul>

        <h2>3. 교통 인프라의 확장: 국도 17호선의 변신</h2>
        <p>인구가 늘어나면 도로가 넓어집니다. 양지면을 관통하여 원삼면으로 이어지는 <strong>국도 17호선</strong> 확장 계획이 진행 중입니다.</p>
        <div class="check-list">
            <strong>🚧 주요 도로망 확충 계획</strong>
            <ul>
                <li><strong>국도 17호선 (양지~평창)</strong>: 상습 정체 구간 6차로 확장 확정 (2030년 준공 목표)</li>
                <li><strong>보개원삼로 확장</strong>: 양지IC에서 클러스터 진입로까지의 연계 확장 건의 중</li>
                <li><strong>국도 42호선 대체 우회도로</strong>: 수원/신갈 접근성 획기적 개선 (이미 개통 완료)</li>
            </ul>
        </div>
        <p>특히 양지면 남곡리 일대에 조성 중인 <strong>양지 지구(약 2,300세대)</strong>와 <strong>국제물류유통단지</strong>는 양지면이 단순한 시골이 아니라, 자족 기능을 갖춘 '미니 신도시'로 변모하고 있음을 보여줍니다.</p>
        """,
        "expert_tip": "지가 상승률 데이터를 보면 원삼면이 압도적이지만, 양지면은 '꾸준함'이 강점입니다. 이미 인프라가 갖춰진 상태에서 배후 수요까지 더해지는 '안정적인 우상향'을 원하신다면 양지면이 정답입니다."
    },
    {
        "filename": "ep03_land_buying.html",
        "ep_num": "Ep.03",
        "title": "좋은 땅 보는 눈 기르기 (남향, 배수, 성토)",
        "subtitle": "초보자가 놓치기 쉬운 토지 확인 체크리스트",
        "content": """
        <p>집은 고쳐 쓸 수 있지만, 땅은 고쳐 쓸 수 없습니다. 한 번 잘못 사면 평생 후회하는 토지 매입, 무엇을 봐야 할까요?</p>
        
        <h2>1. 방향 (남향의 중요성)</h2>
        <p>전원주택에서 햇빛은 생명입니다. 남향 땅은 겨울에 따뜻해서 난방비를 아껴주고, 여름엔 시원합니다. 나침반 어플을 켜고 땅의 방향을 꼭 확인하세요.</p>
        
        <h2>2. 배수 (물 빠짐)</h2>
        <p>비만 오면 물이 고이는 땅은 습기가 차서 집에 곰팡이가 생기기 쉽습니다. 주변보다 지대가 약간 높은 땅, 혹은 배수로 정비가 잘 된 땅을 골라야 합니다.</p>
        
        <h2>3. 성토와 옹벽 (숨은 비용)</h2>
        <p>땅값이 싸다고 덜컥 샀는데, 집을 지으려니 흙을 채우는 비용(성토)과 축대를 쌓는 비용(옹벽)이 수천만 원 깨질 수 있습니다.</p>
        <div class="check-list">
            <strong>✅ 토지 임장 필수 체크리스트</strong>
            <ul>
                <li>진입로 폭이 4m 이상 확보되어 있는가? (소방차 진입 가능)</li>
                <li>전봇대(전기)와 상하수도 관로가 근처에 있는가?</li>
                <li>경사도가 너무 가파르지 않은가? (15도 이상이면 개발행위허가 어려움)</li>
            </ul>
        </div>
        """,
        "expert_tip": "토목 공사가 완료된 단지형 전원주택지를 사는 것이 초보자에게는 가장 안전한 방법일 수 있습니다. 기반 시설 비용이 포함되어 있어 예산 예측이 쉽기 때문입니다."
    },
    {
        "filename": "ep04_bad_land.html",
        "ep_num": "Ep.04",
        "title": "절대 사면 안 되는 땅 (맹지, 기획부동산, 혐오시설)",
        "subtitle": "싸고 좋은 땅은 없습니다. 사기를 피하는 법.",
        "content": """
        <p>"개발 호재가 확실하다", "곧 도로가 난다"는 말에 속아 쓸모없는 땅을 사는 경우가 너무나 많습니다.</p>
        
        <h2>1. 맹지 (Blind Land)</h2>
        <p>길이 없는 땅입니다. 헬리콥터 타고 들어갈 게 아니라면 절대 사면 안 됩니다. 건축 허가 자체가 나지 않습니다. '토지사용승낙서'를 받아오면 된다고 하지만, 현실적으로 매우 어렵습니다.</p>
        
        <h2>2. 혐오 시설 (지도에 안 나옴)</h2>
        <p>축사, 고압 송전탑, 공원 묘지 등은 지도 앱에 잘 표시되지 않습니다. 반드시 현장에 가서 냄새를 맡아보고, 하늘을 쳐다봐야 합니다. 특히 축사 냄새는 바람 방향에 따라 다르니 여러 번 방문해 보세요.</p>
        
        <h2>3. 지분 쪼개기 (기획부동산)</h2>
        <p>하나의 땅을 수십 명이 공유 지분으로 가지고 있는 경우입니다. 내 맘대로 팔 수도 없고, 집을 지을 수도 없습니다. 등기부등본에 소유자가 너무 많다면 뒤도 돌아보지 말고 나오세요.</p>
        """,
        "expert_tip": "계약 전 '토지이용계획확인원'을 반드시 떼어보세요. 용도지역이 무엇인지, 건축이 가능한 땅인지 공무원이 보증하는 서류입니다."
    },
    {
        "filename": "ep05_permit.html",
        "ep_num": "Ep.05",
        "title": "건축 인허가부터 착공까지 (건축신고 vs 허가)",
        "subtitle": "복잡한 행정 절차, 한눈에 정리해 드립니다.",
        "content": """
        <p>땅을 샀으면 이제 관청에 허락을 받아야 합니다. 이 과정이 꽤 복잡한데, 핵심만 정리해 드립니다.</p>
        
        <h2>1. 건축신고 vs 건축허가</h2>
        <ul>
            <li><strong>건축신고</strong>: 연면적 100㎡(약 30평) 이하의 소형 주택. 절차가 간단하고 비용이 적게 듭니다.</li>
            <li><strong>건축허가</strong>: 100㎡ 초과 주택. 감리자를 지정해야 하고 절차가 까다롭습니다.</li>
        </ul>
        <p>실속파 건축주분들은 보통 30평 미만으로 지어 '신고'로 진행하고, 다락방을 활용해 실사용 면적을 넓히는 방법을 씁니다.</p>
        
        <h2>2. 개발행위허가 & 농지전용부담금</h2>
        <p>논이나 밭(농지)에 집을 지으려면 '대지'로 바꿔야 하는데, 이때 세금을 내야 합니다. 공시지가의 30% 정도를 <strong>'농지전용부담금'</strong>으로 납부해야 건축 허가증이 나옵니다.</p>
        """,
        "expert_tip": "인허가는 건축사사무소와 토목측량사무소가 대행해 줍니다. 지역 사정에 밝은(해당 군청 앞) 사무소를 고르는 게 일처리가 빠릅니다."
    },
    {
        "filename": "ep06_construction.html",
        "ep_num": "Ep.06",
        "title": "목조주택 vs 콘크리트주택, 나에게 맞는 공법은?",
        "subtitle": "따뜻한 집을 원한다면 목조, 튼튼한 집을 원한다면 콘크리트?",
        "content": """
        <p>설계 단계에서 가장 많이 하는 고민입니다. "나무로 지을까, 콘크리트로 지을까?"</p>
        
        <h2>1. 철근콘크리트 (RC)</h2>
        <p>우리나라 아파트의 99%가 이 공법입니다. 내구성이 좋고 층간소음에 강하며, 중고로 팔 때 값을 잘 받습니다. 단점은 공사 기간이 길고 단열 성능이 목조에 비해 떨어질 수 있습니다.</p>
        
        <h2>2. 경량목구조 (목조주택)</h2>
        <p>미국, 캐나다 주택의 대부분이 이 방식입니다. 단열 성능이 콘크리트보다 월등히 좋아서 난방비가 적게 듭니다. 공사 기간도 짧습니다. 단점은 누수 관리에 신경 써야 하고, 층간소음에 취약할 수 있습니다.</p>
        
        <div class="highlight-box">
            <strong>🏆 전문가 추천</strong><br>
            단층이나 2층 규모의 전원주택이라면 <strong>'목조주택'</strong>을 추천합니다. 가성비와 단열 면에서 유리하기 때문입니다. 3층 이상 상가주택을 짓는다면 콘크리트가 답입니다.
        </div>
        """,
        "expert_tip": "어떤 공법이든 시공사의 실력이 제일 중요합니다. 그 시공사가 지은 지 3년 이상 된 집을 방문해서 건축주 이야기를 들어보는 게 가장 확실한 검증법입니다."
    },
    {
        "filename": "ep07_tax.html",
        "ep_num": "Ep.07",
        "title": "전원주택 세금 완전 정복 (취득세, 양도세)",
        "subtitle": "세금 폭탄 피하고 1가구 2주택 비과세 챙기는 법",
        "content": """
        <p>집을 사고팔 때 가장 무서운 게 세금이죠. 전원주택 관련 세금 상식, 딱 2가지만 기억하세요.</p>
        
        <h2>1. 토지 취득세는 4.6%</h2>
        <p>주택을 사면 취득세가 1~3%지만, <strong>땅을 사면 4.6%</strong>입니다. (농지는 3.4%). 땅을 먼저 사서 집을 짓는 경우 초기 자금 계획에 이 세금을 꼭 포함해야 합니다.</p>
        
        <h2>2. 농어촌주택 비과세 특례</h2>
        <p>기존에 서울 아파트가 있는 상태에서 시골 전원주택을 사면 2주택자가 되어 양도세가 중과될까요?</p>
        <p><strong>아닙니다!</strong> 용인시 처인구 양지면 같은 읍/면 지역의 공시가격 2억 원 이하 주택을 취득하고 3년 이상 보유하면, 기존 주택을 팔 때 <strong>1가구 1주택으로 간주</strong>해 줍니다. (조특법 제99조의4)</p>
        """,
        "expert_tip": "세법은 자주 바뀝니다. 매수 계약서 도장 찍기 전에 반드시 세무사와 상담하여 '비과세 요건'에 해당하는지 확인받으세요. 상담료 10만 원 아끼려다 세금 1억 더 낼 수 있습니다."
    },
    {
        "filename": "ep08_manage.html",
        "ep_num": "Ep.08",
        "title": "입주 후 관리 매뉴얼 (잔디, 데크, 정화조)",
        "subtitle": "전원주택 관리의 3대장, 이것만 알면 끝!",
        "content": """
        <p>꿈에 그리던 입주! 하지만 관리를 안 하면 집은 금방 흉가가 됩니다. 1년에 딱 3가지만 챙기세요.</p>
        
        <h2>1. 오일스테인 (봄/가을)</h2>
        <p>나무 데크는 햇빛과 비에 약합니다. 1~2년에 한 번씩 오일스테인을 칠해줘야 썩지 않습니다. 롤러로 쓱쓱 문지르면 되니 어렵지 않습니다.</p>
        
        <h2>2. 잔디 깎기 (5월~9월)</h2>
        <p>잔디는 깎아줄수록 옆으로 퍼지며 예뻐집니다. 한여름엔 2주에 한 번씩 깎아야 합니다. 힘들다면 마당 일부를 현무암 판석이나 자갈로 덮는 것도 요령입니다.</p>
        
        <h2>3. 정화조 청소 (연 1회)</h2>
        <p>시골은 하수종말처리장이 연결 안 된 곳이 많아 개별 정화조를 씁니다. 1년에 한 번 정화조 청소차를 불러서 퍼내야 합니다. 비용은 몇만 원 수준입니다.</p>
        """,
        "expert_tip": "혼자 다 하려고 하지 마세요. 잔디 깎기나 방역은 지역 업체에 맡기면 생각보다 저렴하게 해결할 수 있습니다. 전원생활은 '여유'를 즐기러 온 거니까요."
    }
]

def create_series(directory, posts):
    for i, post in enumerate(posts):
        file_path = os.path.join(directory, post['filename'])
        
        # Navigation Links
        prev_link = ""
        next_link = ""
        
        if i > 0:
            prev_post = posts[i-1]
            prev_link = f'<a href="{prev_post["filename"]}">← 이전글: {prev_post["ep_num"]}</a>'
        
        if i < len(posts) - 1:
            next_post = posts[i+1]
            next_link = f'<a href="{next_post["filename"]}">다음글: {next_post["ep_num"]} →</a>'

        html_content = HTML_TEMPLATE.format(
            ep_num=post['ep_num'],
            title=post['title'],
            subtitle=post['subtitle'],
            content=post['content'],
            expert_tip=post['expert_tip'],
            prev_link=prev_link,
            next_link=next_link
        )
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        print(f"Created: {file_path}")

print("Generating Real Estate Expert Series...")
create_series(EXPERT_SERIES_DIR, series_posts)
print("All expert series posts generated successfully!")
