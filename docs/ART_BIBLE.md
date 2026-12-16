# 두근두근 세계여행 · 아트바이블

제1판　·　[기준 코드 v0.10.16](https://github.com/jowon3135-creator/world-travel/blob/31ccc1e110f143906c8aadc871df09560ff8310e/index.html)　·　[게임 열기](https://jowon3135-creator.github.io/world-travel/?v=01016)

공통 규칙과 일본의 사례를 구분해 읽는다. 그림을 누르면 기준 버전의 원본이 열린다. 견본은 게임에서 쓰는 파일을 그대로 연결했다.

## 01 · 방향 — 어디를 여행하든 같은 두 주인공

후지산 기념사진 두 장을 나란히 보자. 주인공은 바뀌어도 같은 날, 같은 장소에서 찍었다는 느낌이 남는다.

[<img src="../japan/fuji-lake-boy.webp" alt="남자 주인공 · 노란 재킷과 짙은 머리" width="390">](https://github.com/jowon3135-creator/world-travel/blob/31ccc1e110f143906c8aadc871df09560ff8310e/japan/fuji-lake-boy.webp)  
남자 주인공 · 노란 재킷과 짙은 머리 · 865×865 · `fuji-lake-boy.webp`

[<img src="../japan/fuji-lake-girl.webp" alt="여자 주인공 · 청록 재킷과 갈색 포니테일" width="390">](https://github.com/jowon3135-creator/world-travel/blob/31ccc1e110f143906c8aadc871df09560ff8310e/japan/fuji-lake-girl.webp)  
여자 주인공 · 청록 재킷과 갈색 포니테일 · 865×865 · `fuji-lake-girl.webp`

**함께 유지할 것**　밝은 표정, 선명한 실루엣, 배낭을 멘 어린 여행자의 시점을 지킨다. 작은 화면에서도 재킷 색과 머리 모양으로 두 사람을 알아볼 수 있어야 한다.

**도시마다 바꿀 것**　지역의 건물 재료, 거리 폭, 빛, 사람들의 행동을 먼저 정한다. 일본의 편의점처럼 그 장소에서 무엇을 해 볼지 떠오르는 소재를 고른다.

**이 문서의 사용법**　그림은 v0.10.16의 실제 원화다. 수치와 파일명은 해당 버전의 구현값이다. 새 장면은 가장 비슷한 견본을 골라 아래의 검수 문장으로 비교한다.

> **검수**　기준 버전에서 학생용 저사양 패드의 개별 사용을 확인했다. 20명 이상 동시 접속은 아직 검증하지 않았다.

## 02 · 주인공 — 발을 기준으로 여덟 방향을 잇는다

화면 아래를 보는 정면에서 시작해 오른쪽을 거쳐 뒷모습으로 돌아간다. 가방과 어깨의 위치를 따라가며 확인한다.

[<img src="../assets/common/traveler-9af1544a0d.webp" alt="주인공 원본 · 5열 × 10행" width="170">](https://github.com/jowon3135-creator/world-travel/blob/31ccc1e110f143906c8aadc871df09560ff8310e/assets/common/traveler-9af1544a0d.webp)  
주인공 원본 · 5열 × 10행 · 700×1600 · `traveler-9af1544a0d.webp`

**시트 읽기**　700×1600 원본을 140×160 칸으로 나눈다. 위 다섯 행은 남자, 아래 다섯 행은 여자다. 각 묶음은 정면, 우하단, 오른쪽, 우상단, 뒷모습 순이다.

**동작과 방향**　첫 열은 대기, 다음 네 열은 걷기다. 오른쪽 세 방향을 좌우 반전해 왼쪽 세 방향을 만든다. 반전되는 옷과 배낭에 글자나 방향 표지를 넣지 않는다.

**화면에서의 크기**　공항에서는 한 칸을 106×122, 일본에서는 126×144로 그린다. 발 좌표 기준으로 왼쪽 위가 각각 (−53, −120), (−63, −141)이다. 투명 여백을 포함한 값이다.

**걸음의 리듬**　공항은 누적 거리 30, 일본은 32 단위마다 다음 프레임으로 넘어간다. 실제로 걸은 거리에 맞춰 팔과 다리를 엇갈리게 한다.

> **검수**　대각선으로 걷다가 멈춘다. 발이 바닥에서 미끄러지거나 머리 크기와 배낭 위치가 갑자기 바뀌지 않아야 한다.

## 03 · 사람 — NPC의 보폭과 역할을 함께 정한다

하루토와 하네다 역의 마이·리쿠는 원본 규격이 다르다. 화면에서는 주인공과 나란히 세워 머리 크기와 발 위치를 비교한다.

[<img src="../assets/npc/npc07-1e88b4597e.webp" alt="편의점의 하루토 · 대기 2칸과 걷기 4칸" width="540">](https://github.com/jowon3135-creator/world-travel/blob/31ccc1e110f143906c8aadc871df09560ff8310e/assets/npc/npc07-1e88b4597e.webp)  
편의점의 하루토 · 대기 2칸과 걷기 4칸 · 1152×256 · `npc07-1e88b4597e.webp`

[<img src="../japan/pair104.webp" alt="하네다공항역 · 마이와 리쿠" width="540">](https://github.com/jowon3135-creator/world-travel/blob/31ccc1e110f143906c8aadc871df09560ff8310e/japan/pair104.webp)  
하네다공항역 · 마이와 리쿠 · 672×352 · `pair104.webp`

**공항형 시트**　1152×256에 192×256짜리 여섯 칸을 둔다. 0·1번은 대기, 2~5번은 걷기다. 공항은 96×128, 일본에서 같은 형식을 쓰는 안내자는 112×150으로 그린다.

**일본 현지형 시트**　pair104, kfriends, hosts는 인물당 한 행에 168×176 네 칸을 쓴다. 0번으로 쉬고 1→2→3→2로 걷는다. 리쿠의 표시 높이는 124, 마이는 140이다. 초기 인물은 walk와 stride를 따로 쓴다.

**새 인물의 동선**　작은 실내는 1명, 넓은 거리는 2~3명을 출발점으로 삼는다. 좌우 위주 동선에는 좌우 보행을 쓰고, 길게 앞뒤로 걷는 역할은 그 방향의 그림을 추가한다. 상인은 자리에서 손을 움직여도 좋다.

> **검수**　걸을 때 발이 번갈아 닿아야 한다. 대화를 누르면 상대가 멈추고, 얼굴·이름표·터치 위치가 함께 움직여야 한다.

## 04 · 공간 — 바닥과 가게 앞에 걸을 자리를 남긴다

벚꽃 거리는 좌우로 펼쳐지고 찻집은 한눈에 들어온다. 화면 안에서 아이가 다음에 누를 곳이 어디인지 먼저 짚어 본다.

[<img src="../japan/sakura-stairs.webp" alt="도쿄 · 거리 양쪽의 출구와 지하로 내려가는 계단" width="540">](https://github.com/jowon3135-creator/world-travel/blob/31ccc1e110f143906c8aadc871df09560ff8310e/japan/sakura-stairs.webp)  
도쿄 · 거리 양쪽의 출구와 지하로 내려가는 계단 · 2048×768 · `sakura-stairs.webp`

[<img src="../japan/chaya.webp" alt="교토 · 한 화면에 담은 찻집" width="540">](https://github.com/jowon3135-creator/world-travel/blob/31ccc1e110f143906c8aadc871df09560ff8310e/japan/chaya.webp)  
교토 · 한 화면에 담은 찻집 · 1182×662 · `chaya.webp`

**카메라와 비율**　일본의 기준 화면은 1280×720이다. 벚꽃 거리 원화 2048×768은 1920×720으로 표시하며 가로로 최대 640만큼 움직인다. 찻집 원화는 1182×662다.

**깊이와 픽셀 밀도**　정면에 가까운 건물과 살짝 내려다보는 바닥을 조합한다. 같은 화면 크기에서 문틀·지붕선·인물 외곽선을 비교한다. 사진 질감이나 지나치게 큰 픽셀 덩어리가 섞이면 다시 맞춘다.

**길 찾기**　가게 앞은 덜 복잡하게 비우고, 출구에는 계단이나 길의 연속처럼 이동을 설명하는 그림을 둔다. 버튼을 가린 상태에서도 출입구가 어디인지 확인한다.

> **검수**　거리를 양 끝까지 왕복한다. 표지판이 엉뚱한 가게를 가리키거나 길이 끊긴 벽 쪽으로 이동을 유도하지 않아야 한다.

## 05 · 공항 — 같은 기능을 서로 다른 건축으로 표현한다

인천의 높은 유리창, 하네다의 따뜻한 노을, 파리의 아치형 골조를 비교한다. 지붕의 윤곽과 창밖 풍경부터 도시별로 달리한다.

[<img src="../assets/airports/icn-626ab1bafb.webp" alt="인천 · 푸른 유리와 넓은 바닥" width="540">](https://github.com/jowon3135-creator/world-travel/blob/31ccc1e110f143906c8aadc871df09560ff8310e/assets/airports/icn-626ab1bafb.webp)  
인천 · 푸른 유리와 넓은 바닥 · 1586×992 · `icn-626ab1bafb.webp`

[<img src="../assets/airports/hnd-58a0d3131e.webp" alt="하네다 · 목재와 저녁빛" width="540">](https://github.com/jowon3135-creator/world-travel/blob/31ccc1e110f143906c8aadc871df09560ff8310e/assets/airports/hnd-58a0d3131e.webp)  
하네다 · 목재와 저녁빛 · 1586×992 · `hnd-58a0d3131e.webp`

[<img src="../assets/airports/cdg-f36e44add9.webp" alt="파리 · 아치가 반복되는 천장" width="540">](https://github.com/jowon3135-creator/world-travel/blob/31ccc1e110f143906c8aadc871df09560ff8310e/assets/airports/cdg-f36e44add9.webp)  
파리 · 아치가 반복되는 천장 · 1586×992 · `cdg-f36e44add9.webp`

**공통 구조**　세 견본은 모두 1586×992다. 뒤쪽에는 세 항공사 창구를 두고 앞쪽에는 사람들이 어울릴 바닥을 남긴다. 같은 장소에서 직원을 주인공과 비교해 머리 크기와 카운터 높이를 정한다.

**배경을 고칠 때**　원본의 기둥, 바닥 줄눈과 창틀을 고정한다. 카운터와 직원만 분리해 크기를 맞추고 드러난 배경을 잇는다. 구간 전체를 눌러서 주변 구조물이 휘지 않게 한다.

**배경 정보와 조작**　운항 전광판은 분위기를 위한 배경 소품이다. 탑승 가능 시간을 제한하지 않는다. 인천 광장과 하네다 전철역으로 이어지는 버튼은 하단 중앙에 둔다.

> **검수**　도시 이름을 가리고도 서로 다른 공항으로 보이는지, 세 창구의 이름표와 실제로 눌리는 위치가 맞는지 확인한다.

## 06 · 장소의 빛 — 조명이 달라져도 인물은 또렷하게

낮의 호숫가, 해 질 무렵의 전통 거리, 밤의 축제에서 시선이 머무는 곳을 하나씩 고른다.

[<img src="../japan/kawaguchi.webp" alt="가와구치호 · 산과 호수의 반영" width="540">](https://github.com/jowon3135-creator/world-travel/blob/31ccc1e110f143906c8aadc871df09560ff8310e/japan/kawaguchi.webp)  
가와구치호 · 산과 호수의 반영 · 1440×810 · `kawaguchi.webp`

[<img src="../japan/higashi.webp" alt="교토 · 오층탑으로 모이는 길" width="540">](https://github.com/jowon3135-creator/world-travel/blob/31ccc1e110f143906c8aadc871df09560ff8310e/japan/higashi.webp)  
교토 · 오층탑으로 모이는 길 · 1182×662 · `higashi.webp`

[<img src="../japan/festival.webp" alt="전등 거리 · 중앙의 금붕어 가게" width="540">](https://github.com/jowon3135-creator/world-travel/blob/31ccc1e110f143906c8aadc871df09560ff8310e/japan/festival.webp)  
전등 거리 · 중앙의 금붕어 가게 · 1672×941 · `festival.webp`

**낮**　산의 눈과 호수의 반영을 한 쌍으로 둔다. 안내자가 서는 자리에는 강한 흰 무늬를 줄여 얼굴과 이름표가 묻히지 않게 한다.

**저녁**　목재와 단풍이 비슷한 색일 때는 밝은 길과 지붕의 어두운 윤곽으로 깊이를 나눈다. 배경의 작은 잎과 전경의 움직이는 낙엽을 구분한다.

**밤**　등불 근처에 밝은 색을 모으고 지붕 아래에 어두운 면을 남긴다. 불빛 변화는 국소적으로 준다. 바닥에는 이동 표시가 읽힐 정도의 명암 차이를 확보한다.

> **검수**　패드 크기로 줄여 본다. 주인공의 얼굴, 상호작용할 장소, 이동할 바닥이 순서대로 보이면 통과다.

## 07 · 이동 — 차창 밖의 속도로 거리를 보여 준다

창틀에 가까운 물체부터 빠르게 지나간다. 두 주인공의 옷과 좌석은 불투명하게 유지하고, 풍경은 창문으로만 보이게 한다.

[<img src="../japan/express104.webp" alt="신칸센 실내 · 위는 남자, 아래는 여자" width="346">](https://github.com/jowon3135-creator/world-travel/blob/31ccc1e110f143906c8aadc871df09560ff8310e/japan/express104.webp)  
신칸센 실내 · 위는 남자, 아래는 여자 · 1182×1330 · `express104.webp`

[<img src="../japan/fuji104.webp" alt="신칸센과 버스의 공통 원경" width="540">](https://github.com/jowon3135-creator/world-travel/blob/31ccc1e110f143906c8aadc871df09560ff8310e/japan/fuji104.webp)  
신칸센과 버스의 공통 원경 · 1676×939 · `fuji104.webp`

**비행기**　출발 공항의 이륙 → 도착 도시의 기내 풍경 → 도착 공항의 착륙을 조합한다. 기내는 남자 yellow, 여자 green이다. 왼쪽 아래 경로 지도와 얼굴이 겹치지 않게 한다.

**전철과 신칸센**　전철은 5.5초, 신칸센은 7초다. 신칸센에서는 산, 차밭, 전신주 순으로 더 빨리 지나간다. 왕복 시 배경 진행 방향을 바꾸고 승객의 시선과 재킷을 확인한다.

**역에서 보이는 것**　마주 보는 긴 좌석에서는 승객들이 차 안쪽을 향한다. 승강장에서 보는 승객과 이동 장면에서 창밖을 보는 주인공은 따로 그린다.

> **검수**　양방향으로 탑승한다. 창틀과 어깨 경계에 풍경이 새지 않고, 멀리 있는 산이 전신주보다 천천히 지나가야 한다.

## 08 · 기념사진 — 한 장으로 체험을 떠올리게 한다

손, 표정, 물건이 하나의 동작을 설명하게 한다. 사진을 작게 줄여도 무슨 일이 있었는지 알 수 있어야 한다.

[<img src="../japan/fuji-window-girl.webp" alt="이동 · 창밖을 보는 순간" width="390">](https://github.com/jowon3135-creator/world-travel/blob/31ccc1e110f143906c8aadc871df09560ff8310e/japan/fuji-window-girl.webp)  
이동 · 창밖을 보는 순간 · 865×865 · `fuji-window-girl.webp`

[<img src="../japan/goldfish-boy.webp" alt="체험 · 세 마리를 잡은 뒤" width="390">](https://github.com/jowon3135-creator/world-travel/blob/31ccc1e110f143906c8aadc871df09560ff8310e/japan/goldfish-boy.webp)  
체험 · 세 마리를 잡은 뒤 · 865×865 · `goldfish-boy.webp`

[<img src="../japan/fuji-gift-girl.webp" alt="기념품 · 손에 든 물건" width="390">](https://github.com/jowon3135-creator/world-travel/blob/31ccc1e110f143906c8aadc871df09560ff8310e/japan/fuji-gift-girl.webp)  
기념품 · 손에 든 물건 · 865×865 · `fuji-gift-girl.webp`

**구도**　세 원본은 각각 865×865다. 얼굴과 핵심 소품을 프레임 안에 두고 배경에 장소의 단서를 남긴다. 남녀 버전을 각각 완성된 자세로 그린다. 보행 그림 위에 팔만 붙이지 않는다.

**시간과 표시**　후지산 버스는 6.8초다. 먼저 버스 외관을 보이고 전체 진행률 26~88% 사이에 창가 사진을 서서히 겹친다. 사진은 갈 때 왼쪽, 돌아올 때 오른쪽에 놓는다.

**기록을 위한 연결**　교통, 구입, 체험, 기념사진마다 어떤 순간에 어느 그림을 보여 줄지 정한다. 성공 전에 나간 경우와 두 번 성공한 경우를 따로 시험한다. 배낭 앨범과 영구 저장은 후속 설계다.

> **검수**　남녀 두 버전의 얼굴·손가락·소품을 확대하고, 같은 사진을 작게 줄여 표정과 장소가 여전히 읽히는지 확인한다.

## 09 · 체험 — 누른 위치와 결과를 맞춘다

같은 장소에서도 관찰, 손으로 하는 체험, 결과 사진은 화면의 주인공이 다르다.

[<img src="../japan/matcha.webp" alt="교토 찻집 · 그릇과 거품" width="540">](https://github.com/jowon3135-creator/world-travel/blob/31ccc1e110f143906c8aadc871df09560ff8310e/japan/matcha.webp)  
교토 찻집 · 그릇과 거품 · 1672×941 · `matcha.webp`

[<img src="../japan/koi.webp" alt="전등 거리 · 금붕어 원화" width="540">](https://github.com/jowon3135-creator/world-travel/blob/31ccc1e110f143906c8aadc871df09560ff8310e/japan/koi.webp)  
전등 거리 · 금붕어 원화 · 960×320 · `koi.webp`

[<img src="../japan/kcards.webp" alt="교토 · 인물별 체험 사진" width="540">](https://github.com/jowon3135-creator/world-travel/blob/31ccc1e110f143906c8aadc871df09560ff8310e/japan/kcards.webp)  
교토 · 인물별 체험 사진 · 1774×887 · `kcards.webp`

**말차**　찻잔이 놓이는 바탕과 움직이는 차선(말차를 젓는 도구)을 분리한다. 손으로 화면을 가려도 거품의 변화가 보이도록 한다. 완성 컷에서는 찻잔과 표정이 함께 보인다.

**금붕어**　화면에서 보이는 물고기의 위치와 잡히는 위치를 맞춘다. 세 마리를 모두 잡은 뒤 성공 사진을 보여 준다. 두 마리에서 중단하면 성공으로 처리하지 않는다.

**360도 야경**　skyline111은 3068×724다. 좌우 448씩 반대편 풍경을 이어 붙인 가운데 2172가 한 바퀴다. 한 번에 4분의 1바퀴씩 950ms 동안 이동한다.

> **검수**　왼쪽으로 네 번, 오른쪽으로 네 번 돌린다. 첫 장면과 마지막 장면의 건물과 빛이 끊어지거나 중복되지 않아야 한다.

## 10 · 조작 — 손가락은 목적지를 고르고 원은 도착점을 보여 준다

바닥, 이동 표시, 인물, 이름표, 화면 고정 버튼을 따로 다룬다. 실제로 어디에 설지와 무엇을 누를지 구분해 보여 준다.

[<img src="../japan/shop.webp" alt="편의점 · 계산대와 손님이 서는 바닥" width="540">](https://github.com/jowon3135-creator/world-travel/blob/31ccc1e110f143906c8aadc871df09560ff8310e/japan/shop.webp)  
편의점 · 계산대와 손님이 서는 바닥 · 1672×941 · `shop.webp`

[<img src="../japan/station103.webp" alt="하네다공항역 · 승강장과 출입문" width="540">](https://github.com/jowon3135-creator/world-travel/blob/31ccc1e110f143906c8aadc871df09560ff8310e/japan/station103.webp)  
하네다공항역 · 승강장과 출입문 · 1672×941 · `station103.webp`

**목적지**　drawWalkTarget은 반지름 28×13, 선 두께 5, 색 #058F95의 타원을 그린다. 바닥 위, 인물 아래에 놓고, 새 목적지가 생기면 옮기고 도착하면 지운다. 벚꽃 거리는 가로 좌표에서 cameraX를 뺀다.

**이름표**　주인공이 가까우면 몸이 이름표를 가린다. 멀면 이름표가 앞에 온다. 일본에서는 발의 Y와 대상의 바닥 기준선을 비교한다. 이름표를 위로 밀지 않는다. 고정 출구는 별도로 둔다.

**색과 터치**　일본의 장소 버튼은 #FFDC74, 일반 버튼은 #FFF6DC, 글자는 #183951이다. 공항 하단 출구는 #FFD55D다. 이동 화면은 브라우저의 터치 강조를 투명하게 하고 버튼과 키보드 반응은 유지한다.

> **검수**　계산대 앞뒤를 지나고 이동 중 목적지를 바꾼다. 이름표가 뜨거나 화면 전체가 파랗게 번쩍이지 않아야 한다.

## 11 · 제작 검수 — 새 여행지 한 곳을 만들 때

첫 장면부터 모든 국가에 공통으로 필요한 항목과 그 장소에서만 의미가 있는 요소를 나눠 적는다.

[<img src="../japan/tokyohub.webp" alt="도쿄역 · 이동과 환승" width="540">](https://github.com/jowon3135-creator/world-travel/blob/31ccc1e110f143906c8aadc871df09560ff8310e/japan/tokyohub.webp)  
도쿄역 · 이동과 환승 · 1440×810 · `tokyohub.webp`

[<img src="../japan/tower.webp" alt="도쿄타워 · 관찰과 촬영" width="540">](https://github.com/jowon3135-creator/world-travel/blob/31ccc1e110f143906c8aadc871df09560ff8310e/japan/tower.webp)  
도쿄타워 · 관찰과 촬영 · 1182×662 · `tower.webp`

**1　장소의 이유**　한 문장으로 쓴다. 예를 들어 “교토의 찻집에서 차선을 움직여 말차에 거품을 낸다.”처럼 장소, 행동, 눈에 보이는 결과를 담는다.

**2　제작 의뢰**　장소와 시간대 / 닮아야 할 견본 두 장 / 카메라와 바닥선 / 출입구 / NPC 수와 동선 / 체험 소품 / 남녀 결과 컷 / 별도 제작할 버튼과 글자를 기록한다.

**3　한 화면 검수**　먼저 원화에 실제 크기의 주인공과 NPC 한 명을 세운다. 문과 카운터 크기, 발과 그림자, 실제 터치 위치, 가려지는 이름표를 확인한 뒤 나머지 그림을 만든다.

**4　연결 검수**　패드에서 입장 → 이동 → 대화 → 체험 중단 → 재도전 → 성공 → 복귀를 진행한다. 새 이미지는 필요한 장소에서 불러오고, 다시 방문했을 때 누락이나 지연이 있는지 확인한다.

> **검수**　새 견본을 채택할 때는 파일 경로와 기준 버전, 달라진 이유를 함께 남긴다. 이전 기준은 Git 기록에서 확인한다.
