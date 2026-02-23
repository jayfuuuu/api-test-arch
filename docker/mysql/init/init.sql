-- =============================================
-- API Test Database Initialization Script
-- Schema mirrors iSport API response structure
-- =============================================

SET NAMES utf8mb4;
SET CHARACTER SET utf8mb4;

USE api_test_db;

-- i_sport activity table (mirrors the API response structure)
CREATE TABLE IF NOT EXISTS activities (
    id                         INT AUTO_INCREMENT PRIMARY KEY,
    activity_no                VARCHAR(50)  NOT NULL UNIQUE COMMENT '活動編號 (activityNo)',
    activity_kind              VARCHAR(50)  NOT NULL COMMENT '活動類別 (activityKind): 體育賽事, 系列活動, 運動課程',
    activity_type              VARCHAR(50)  NOT NULL COMMENT '活動類型 (activityType): 技擊類, 球類 等',
    activity_name              VARCHAR(255) NOT NULL COMMENT '活動名稱 (activityName)',
    activity_county            VARCHAR(20)  NOT NULL COMMENT '活動縣市 (activityCounty): 臺北市, 臺中市 等',
    activity_contents          TEXT         DEFAULT NULL COMMENT '活動內容 (activityContents)',
    activity_date_begin        VARCHAR(20)  NOT NULL COMMENT '活動起始日期 (activityDateBegin): 民國年 115/02/26',
    activity_date_end          VARCHAR(20)  NOT NULL COMMENT '活動結束日期 (activityDateEnd): 民國年 115/02/28',
    activity_organizer         VARCHAR(255) DEFAULT NULL COMMENT '主辦單位 (activityOrganizer)',
    activity_contact_name      VARCHAR(100) DEFAULT NULL COMMENT '聯絡人姓名 (activityContactName)',
    activity_contact_mobile_no VARCHAR(50)  DEFAULT NULL COMMENT '聯絡人手機 (activityContactMobileNo)',
    activity_contact_tel_no    VARCHAR(50)  DEFAULT NULL COMMENT '聯絡人電話 (activityContactTelNo)',
    activity_participants      VARCHAR(255) DEFAULT NULL COMMENT '參與對象 (activityParticipants)',
    activity_website           VARCHAR(500) DEFAULT NULL COMMENT '活動網站 (activityWebsite)',
    activity_close_mark        CHAR(1)      DEFAULT 'N' COMMENT '是否結束 (activityCloseMark): Y/N',
    created_at                 TIMESTAMP    DEFAULT CURRENT_TIMESTAMP,
    updated_at                 TIMESTAMP    DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_county (activity_county),
    INDEX idx_kind (activity_kind),
    INDEX idx_date_begin (activity_date_begin)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Insert sample data for testing
INSERT INTO activities (
    activity_no, activity_kind, activity_type, activity_name, activity_county,
    activity_contents, activity_date_begin, activity_date_end,
    activity_organizer, activity_contact_name, activity_contact_mobile_no,
    activity_contact_tel_no, activity_participants, activity_website, activity_close_mark
) VALUES
(
    'A000024367', '體育賽事', '技擊類', '2026臺中城市盃福爾摩沙跆拳道公開賽', '臺中市',
    '競賽日期：115年 02月 26 日 至03月 02 日（星期四、五、六、日、一）\n競賽地點：國立臺灣體育大學體育館 (臺中市北區雙十路一段16號)\n比賽項目：品勢、對打、對打團體、競速踢擊、擊破\n',
    '115/02/26', '115/02/28',
    '中華跆拳道協會', '林依婷', '0989856528',
    '', '原住民族、大專、國小、國中、幼兒、新住民、親子', '', 'N'
),
(
    'A000024350', '體育賽事', '球類', '115年臺北市青年盃羽球錦標賽', '臺北市',
    '競賽日期：115年 03月 08 日 至03月 09 日（星期六、日）\n競賽地點：臺北體育館 (臺北市松山區南京東路四段10號)\n比賽項目：男女單打、男女雙打、混合雙打\n',
    '115/03/08', '115/03/09',
    '臺北市體育總會羽球協會', '王小明', '0912345678',
    '02-27112345', '大專、社會人士', 'https://example.com/badminton', 'N'
),
(
    'A000024355', '系列活動', '水域類', '115年新北市全民親水嘉年華', '新北市',
    '活動日期：115年 04月 12 日（星期六）\n活動地點：新北市碧潭風景區\n活動項目：親子獨木舟、SUP體驗、水域安全講座\n',
    '115/04/12', '115/04/12',
    '新北市政府體育處', '陳美華', '0933456789',
    '02-29603456', '親子、一般民眾、新住民', '', 'N'
),
(
    'A000024360', '運動課程', '體適能類', '115年臺中市銀髮族體適能課程', '臺中市',
    '課程日期：115年 03月 01 日 至06月 30 日（每週二、四）\n課程地點：臺中市國民運動中心\n課程項目：有氧運動、肌力訓練、伸展運動\n',
    '115/03/01', '115/06/30',
    '臺中市政府運動局', '張志偉', '0955678901',
    '04-22289111', '銀髮族、一般民眾', 'https://example.com/senior-fitness', 'N'
),
(
    'A000024370', '體育賽事', '田徑類', '115年全國中等學校田徑錦標賽', '高雄市',
    '競賽日期：115年 03月 15 日 至03月 18 日（星期六至星期二）\n競賽地點：高雄國家體育場\n比賽項目：徑賽、田賽、全能\n',
    '115/03/15', '115/03/18',
    '中華民國田徑協會', '李建國', '0966789012',
    '07-58623456', '國中、高中', '', 'N'
),
(
    'A000024100', '體育賽事', '球類', '114年基隆市市長盃籃球賽', '基隆市',
    '競賽日期：114年 11月 15 日 至11月 16 日（星期六、日）\n競賽地點：基隆市立體育館\n比賽項目：男子組、女子組\n',
    '114/11/15', '114/11/16',
    '基隆市體育會籃球委員會', '周大力', '0977890123',
    '02-24223456', '社會人士、大專', '', 'Y'
),
(
    'A000024387', '體育賽事', '其他運動', '2026第20屆愛知-名古屋亞洲運動會《第五人格》培訓隊選拔賽', '臺北市',
    '一、\t時間﹝期程﹞：\n（一）\t報名：2026年1月2日至1月23日\n（二）\t競賽：2026年1月31日至2月1日\n二、\t地點：康朋數位攝影棚（臺北市大安區忠孝東路4段148號8樓之5）\n三、\t參加對象及其人數：\n（一）\t選拔賽不分參賽性別，以混合組方式競賽。\n（二）\t按我國遊戲軟體分級之最低年齡規範，《第五人格》為輔15級，參賽選手須年滿15歲方可以參賽；未滿18歲參賽選手須繳交家長同意書。\n（三）\t選手所屬遊戲帳號因違反遊戲條款遭停用者不得參賽；受本會、IESF國際電子競技總會、AESF亞洲電子體育聯合會或職業電競賽事、遊戲原廠官方禁賽處分者不得參賽。\n（四）\t每隊參賽選手7人（5名先發、1名替補），預計參賽隊伍數8至16隊（56至112人）\n四、\t內容：\n（一）\t初賽為線上賽，採一戰決勝制（Best of 1）單敗淘汰賽，取前8名晉級至複賽。\n（二）\t複賽為線上賽，採三戰兩勝制（Best of 3）單敗淘汰賽，先贏得2局勝利者晉級，取前4名晉級至決賽。\n（三）\t決賽為線下賽，採三戰兩勝制（Best of 3）雙敗淘汰賽，先贏得2局勝利者晉級。\n（四）\t比賽版本：《第五人格》最新版本。\n（五）\t比賽裝置：智慧型手機\n五、宣傳方式\n網路、臉書等公開媒體社群宣傳。\n協會官網：https://ctesa.com.tw/\n協會臉書：https://www.facebook.com/ChineseTaipeiEsportsAssociation\n協會YOUTUBE：https://www.youtube.com/@ctesa2012\n協會TWITCH：https://www.twitch.tv/ctesatw\n\n六、預期效益\n本選拔賽為選拔2026亞運培訓隊，冠軍隊伍選手得參與115年培訓計畫，爭取參賽亞運及獲得銅牌以上成績。\n\n七、選手保險\n保險規劃符合「全國性體育團體經費補助辦法」第6條及同條第2項所訂保險額度辦理保險事宜。\n(一)每一個人身體傷亡：新臺幣300萬元。\n(二)每一事故身體傷亡：新臺幣1,500萬元。\n(三)每一事故財物損失：新臺幣200萬元。\n(四)保險期內保險總額：新臺幣3,400萬元。\n\n八、個人資料揭露\n中華民國電子競技運動協會(以下簡稱本會)依個人資料保護法(以下簡稱個資法)第 8 條之規定，告知台端下列事項，請台端於填寫報名表前詳閱：\n(一)、本會基於執行辦理賽事所需，向台端蒐集個人資料，利用方式為執行賽事\n範圍內進行資料處理、行政事務、發送相關訊息等，交付教育部運動部全民運動署基本資料登錄，及提供國民體育法第八條第三項所訂之全國性綜合運動賽會查詢資料內容。\n(二)、本會蒐集之台端個人資料，台端依個資法第 3 條規定得向本會請求查詢閱覽、補充或更正、停止蒐集處理或利用，必要時亦可請求刪除(請電洽：02-8786-9081)；惟台端若拒絕提供個人資料，將無法報名此次比賽。\n(三)、報名視同同意前項內容。\n',
    '115/02/01', '115/02/01',
    '中華民國電子競技運動協會', '曾鈵元', '',
    '(02)87869081', '不限制參與對象', '', 'N'
),
(
    'A000024390', '體育賽事', '其他運動', '2026第20屆愛知-名古屋亞洲運動會競技武術、魔法氣泡培訓隊選拔賽', '臺北市',
    '競技武術、魔法氣泡選拔賽\n競技武術包含鐵拳8、拳皇XV、快打旋風6三個項目。\n共選出競技武術、魔法氣泡培訓選手。',
    '115/02/01', '115/02/01',
    ' 中華民國電子競技運動協會', '陳品蓉', '',
    '(02)87869081', '不限制參與對象', '', 'N'
);
