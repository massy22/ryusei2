#!/usr/bin/env python3
"""
流星のロックマン2 エリア別マップ攻略ページ・SVG接続図 ジェネレータ

使い方（リポジトリルートから実行）:
    python3 scripts/generate-maps.py

処理内容:
    content/docs/ 配下の既存データベース（ウイルス・ボスキャラ・ライブラリ・
    HPメモリ・アビリティ・ウォーロックの武器・ショップ・サブイベント等）を
    エリア別に逆引き集計し、以下を自動生成・更新します。
      - content/docs/マップ/_index.md（ワールド接続 SVG 図＋地域ナビ）
      - content/docs/マップ/<地域名>/_index.md（地域別 SVG 接続図＋エリア詳細）

エリア構造を変更したい場合は、本ファイル内の REGIONS / ALIASES を編集して
再実行してください。
"""

import os
import re
import html
import unicodedata
from collections import defaultdict

BASE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "content", "docs")

def norm(s):
    s = unicodedata.normalize("NFKC", s)
    return s.replace("　", " ").strip()

def strip_md_links(s):
    return re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', s)

def hugo_anchor(text):
    # Hugo Goldmark default Japanese heading ID matches lowercased text stripping punctuation
    t = text.strip().lower()
    t = re.sub(r'[・（）()「」『』！!？?：:～〜/／、。,.]', '', t)
    t = re.sub(r'\s+', '-', t)
    return t

# Region definitions with exact tree structure (parent -> children) from マップ/_index.md
REGIONS = [
    {
        "slug": "コダマタウン",
        "title": "コダマタウン",
        "seoTitle": "【流星のロックマン2】コダマタウン・スカイウェーブのマップ攻略（ウイルス・入手アイテム）｜CHIPCOM",
        "desc": "『流星のロックマン2』コダマタウン周辺とコダマタウンのスカイウェーブのエリア接続図、出現ウイルス、ミステリーウェーブ、HPメモリ、ショップ、サブイベントの逆引きまとめ。",
        "weight": 10,
        "summary": "スバルの家・BIGWAVE・各家電の電波・スカイウェーブなど序盤の拠点エリア。",
        "tree": [
            ("コダマタウン", None),
            ("スバルのリビング", "コダマタウン"),
            ("スバルの部屋", "スバルのリビング"),
            ("パソコンの電波", "スバルの部屋"),
            ("テレビの電波", "スバルのリビング"),
            ("いいんちょうのへや", "コダマタウン"),
            ("オシャレタンスの電波", "いいんちょうのへや"),
            ("ゴン太のへや", "コダマタウン"),
            ("ごちゃごちゃハコの電波", "ゴン太のへや"),
            ("キザマロの部屋", "コダマタウン"),
            ("ふみだいの電波", "キザマロの部屋"),
            ("BIGWAVE", "コダマタウン"),
            ("ワゴンセールの電波", "BIGWAVE"),
            ("あかポストの電波", "コダマタウン"),
            ("オンスイプールの電波", "コダマタウン"),
            ("イヌごやの電波", "コダマタウン"),
            ("カンバンの電波", "コダマタウン"),
            ("コダマタウンのスカイウェーブ", "コダマタウン"),
        ],
        "external_links": [
            ("コダマタウンのスカイウェーブ", "ドンブラー村のスカイウェーブ", "../ドンブラー村/"),
            ("コダマタウンのスカイウェーブ", "ナンスカのスカイウェーブ", "../ナンスカ/"),
            ("コダマタウンのスカイウェーブ", "バミューダラビリンス", "../バミューダラビリンス-ムー大陸/"),
            ("コダマタウン", "裏コダマタウンの電波", "../裏エリア-じげんのハザマ/"),
        ],
        "subevent_region": "コダマタウン",
    },
    {
        "slug": "ロッポンドーヒルズ",
        "title": "ロッポンドーヒルズ",
        "seoTitle": "【流星のロックマン2】ロッポンドーヒルズ・TKタワー・映画館のマップ攻略｜CHIPCOM",
        "desc": "『流星のロックマン2』ヒルズ前どおり、ロッポンドーヒルズ、ショッピングプラザ、映画館、TKタワー1・2のエリア接続図、EX/SPボス、ウイルス、入手アイテム逆引きまとめ。",
        "weight": 20,
        "summary": "ショッピングプラザ・映画館・びじゅつかん・TKタワー1〜2。ファントム・ブラックやオヒュカス・クイーンが出現。",
        "tree": [
            ("ヒルズ前どおり", None),
            ("デンパひょうしきの電波", "ヒルズ前どおり"),
            ("ロッポンドーヒルズ", "ヒルズ前どおり"),
            ("メインディスプレイの電波", "ロッポンドーヒルズ"),
            ("サブディスプレイの電波", "ロッポンドーヒルズ"),
            ("ショッピングプラザ", "ロッポンドーヒルズ"),
            ("カンシカメラの電波", "ショッピングプラザ"),
            ("えいがかん", "ショッピングプラザ"),
            ("いちゃいちゃシートの電波", "えいがかん"),
            ("TKタワー1", "ロッポンドーヒルズ"),
            ("びじゅつかん", "TKタワー1"),
            ("ふるいそうがんきょうの電波", "TKタワー1"),
            ("TKタワー2", "TKタワー1"),
            ("カンリシステムの電波", "TKタワー2"),
        ],
        "external_links": [],
        "subevent_region": "ロッポンドーヒルズ",
    },
    {
        "slug": "ヤエバリゾート",
        "title": "ヤエバリゾート",
        "seoTitle": "【流星のロックマン2】ヤエバリゾート・ゲレンデのマップ攻略（ボス・ウイルス・アイテム）｜CHIPCOM",
        "desc": "『流星のロックマン2』ヤエバリゾート、リゾートホテル、グルメタウン、ゲレンデ1・2のエリア接続図、オックス・イエティ・キャンサー出現場所、ウイルス、入手アイテムまとめ。",
        "weight": 30,
        "summary": "リゾートホテル・グルメタウン・ゲレンデ1〜2。オックス・イエティ・キャンサーのEX/SPボスやここうのカケラ6を収録。",
        "tree": [
            ("ヤエバリゾート", None),
            ("フンスイデンパの電波", "ヤエバリゾート"),
            ("ユキダルマの電波", "ヤエバリゾート"),
            ("リゾートホテル", "ヤエバリゾート"),
            ("しゅくはくパネルの電波", "リゾートホテル"),
            ("おみやげパネルの電波", "リゾートホテル"),
            ("スウィートルーム", "リゾートホテル"),
            ("てんがいベッドの電波", "スウィートルーム"),
            ("グルメタウン", "ヤエバリゾート"),
            ("きょだいてっぱんの電波", "グルメタウン"),
            ("わすれさられたこおりのぞうの電波", "グルメタウン"),
            ("ゲレンデ1", "グルメタウン"),
            ("クリスマスツリーの電波", "ゲレンデ1"),
            ("ゲレンデ2", "ゲレンデ1"),
            ("こわれたリフトの電波", "ゲレンデ2"),
        ],
        "external_links": [],
        "subevent_region": "ヤエバリゾート",
    },
    {
        "slug": "ドンブラー村",
        "title": "ドンブラー村",
        "seoTitle": "【流星のロックマン2】ドンブラー村・ドンブラー湖のマップ攻略（ボス・ウイルス・アイテム）｜CHIPCOM",
        "desc": "『流星のロックマン2』ドンブラー村、ドッシーのいりえ、てんぼうだい、ドンブラー湖1・2のエリア接続図、ブラキオ・ゴート出現場所、ウイルス、入手アイテム逆引きまとめ。",
        "weight": 40,
        "summary": "ドッシーのいりえ・てんぼうだい・ドンブラー湖1〜2。ブラキオ・ウェーブやゴート・カンフー、ここうのカケラ5を収録。",
        "tree": [
            ("ドンブラー村", None),
            ("フランクフルトやの電波", "ドンブラー村"),
            ("ハウスセキュリティの電波", "ドンブラー村"),
            ("クックドゥドゥルドゥの電波", "ドンブラー村"),
            ("ドンブラー村のスカイウェーブ", "ドンブラー村"),
            ("ドッシーのいりえ", "ドンブラー村"),
            ("カンシひつじの電波", "ドッシーのいりえ"),
            ("てんぼうだい", "ドンブラー村"),
            ("そうがんきょうの電波", "てんぼうだい"),
            ("ドンブラー湖1の電波", "てんぼうだい"),
            ("おうかんの電波", "ドンブラー湖1の電波"),
            ("ちんぼつせんの電波", "ドンブラー湖1の電波"),
            ("ドンブラー湖2の電波", "ドンブラー湖1の電波"),
            ("ミスター・タコの電波", "ドンブラー湖2の電波"),
        ],
        "external_links": [
            ("ドンブラー村のスカイウェーブ", "コダマタウンのスカイウェーブ", "../コダマタウン/"),
        ],
        "subevent_region": "ドンブラー村",
    },
    {
        "slug": "ナンスカ",
        "title": "ナンスカ",
        "seoTitle": "【流星のロックマン2】ナンスカ・ナンスカ遺跡のマップ攻略（ボス・ウイルス・アイテム）｜CHIPCOM",
        "desc": "『流星のロックマン2』ナンスカ、ナンスカ地上絵、ナンスカ遺跡1・2、スカイウェーブのエリア接続図、コンドル・ジェミニ・ハープ・ブライSX出現場所と入手アイテムまとめ。",
        "weight": 50,
        "summary": "ナンスカ地上絵・ナンスカ遺跡1〜2・スカイウェーブ。コンドル・ジェミニ・ハープ・ブライSXや強力な武器が集中。",
        "tree": [
            ("ナンスカ", None),
            ("ムーのぞうの電波", "ナンスカ"),
            ("でんりゅうイワの電波", "ナンスカ"),
            ("ナンスカのスカイウェーブ", "ナンスカ"),
            ("ナンスカちじょうえ", "ナンスカ"),
            ("アンモナイトの電波", "ナンスカちじょうえ"),
            ("こだいトンボの電波", "ナンスカちじょうえ"),
            ("ナンスカいせき1", "ナンスカちじょうえ"),
            ("ナンスカいせき2", "ナンスカいせき1"),
            ("せいなるほのおの電波", "ナンスカいせき2"),
        ],
        "external_links": [
            ("ナンスカのスカイウェーブ", "コダマタウンのスカイウェーブ", "../コダマタウン/"),
        ],
        "subevent_region": "ナンスカ",
    },
    {
        "slug": "バミューダラビリンス-ムー大陸",
        "title": "バミューダラビリンス・ムー大陸",
        "seoTitle": "【流星のロックマン2】バミューダラビリンス・ムー大陸のマップ攻略（ボス・ウイルス・アイテム）｜CHIPCOM",
        "desc": "『流星のロックマン2』バミューダラビリンス、オリヒメのアジト、天空の大階段、ムー大陸・へいしの間・ゆりかごの間・大神殿のエリア接続図と出現ボス・入手アイテムまとめ。",
        "weight": 60,
        "summary": "終盤ダンジョン群。エンプティー・ブライEX/SP、ここうのカケラ4、カイザーナックルやショップを収録。",
        "tree": [
            ("バミューダラビリンス", None),
            ("オリヒメのアジトの電波", "バミューダラビリンス"),
            ("てんくうのだいかいだん", "バミューダラビリンス"),
            ("ムーたいりく", "てんくうのだいかいだん"),
            ("シンカンのぞうの電波", "ムーたいりく"),
            ("へいしの間", "ムーたいりく"),
            ("エランドの電波", "へいしの間"),
            ("ゆりかごの間", "へいしの間"),
            ("モンショウの電波", "ゆりかごの間"),
            ("大神殿", "ゆりかごの間"),
        ],
        "external_links": [
            ("バミューダラビリンス", "コダマタウンのスカイウェーブ", "../コダマタウン/"),
        ],
        "subevent_region": None,
    },
    {
        "slug": "裏エリア-じげんのハザマ",
        "title": "裏エリア・じげんのハザマ",
        "seoTitle": "【流星のロックマン2】裏エリア・じげんのハザマのマップ攻略（IFボス・アポロン・レアカード）｜CHIPCOM",
        "desc": "『流星のロックマン2』クリア後エリア（裏コダマタウン・各地の裏エリア・じげんのハザマ1・2）の接続図、全IFボス・オリガ・アポロン出現場所、レアカード・アビリティ逆引きまとめ。",
        "weight": 70,
        "summary": "クリア後やり込みエリア。全IFボス・オリガ・アポロン・フレイム、裏TKタワー2のスターカードショップ、最上位アビリティを網羅。",
        "tree": [
            ("裏コダマタウンの電波", None),
            ("こわれたバスていの電波", "裏コダマタウンの電波"),
            ("じげんのハザマ1", "裏コダマタウンの電波"),
            ("じげんのハザマ2", "じげんのハザマ1"),
            ("裏ロッポンドーヒルズの電波", "じげんのハザマ1"),
            ("こわれたディスプレイの電波", "裏ロッポンドーヒルズの電波"),
            ("裏TKタワー2の電波", "じげんのハザマ1"),
            ("裏ゲレンデ2の電波", "じげんのハザマ1"),
            ("裏ドッシーのいりえの電波", "じげんのハザマ1"),
            ("とまったふうしゃの電波", "裏ドッシーのいりえの電波"),
            ("裏ドンブラー湖2の電波", "じげんのハザマ1"),
            ("裏ナンスカちじょうえの電波", "じげんのハザマ1"),
            ("裏ナンスカいせき2の電波", "じげんのハザマ1"),
            ("ナンスカのオトメの電波", "裏ナンスカいせき2の電波"),
        ],
        "external_links": [
            ("裏コダマタウンの電波", "コダマタウン", "../コダマタウン/"),
        ],
        "subevent_region": None,
    },
]

ALIASES = {
    "裏コダマタウンの電波": ["裏コダマタウン"],
    "こわれたバスていの電波": ["こわれたバスてい", "壊れたバス停"],
    "じげんのハザマ1": ["じげんのハザマ1", "じげんのはざま1", "次元の狭間1"],
    "じげんのハザマ2": ["じげんのハザマ2", "じげんのはざま2", "次元の狭間2"],
    "裏ロッポンドーヒルズの電波": ["裏ロッポンドーヒルズ"],
    "こわれたディスプレイの電波": ["こわれたディスプレイ", "壊れたディスプレイ"],
    "裏TKタワー2の電波": ["裏TKタワー2", "裏TKタワー"],
    "裏ゲレンデ2の電波": ["裏ゲレンデ2", "裏ゲレンデ"],
    "裏ドッシーのいりえの電波": ["裏ドッシーのいりえ", "裏ドッシーの入り江"],
    "とまったふうしゃの電波": ["とまったふうしゃ", "止まった風車"],
    "裏ドンブラー湖2の電波": ["裏ドンブラー湖2", "裏ドンブラー湖"],
    "裏ナンスカちじょうえの電波": ["裏ナンスカちじょうえ", "裏ナンスカ地上絵", "裏ナンスカのちじょうえ"],
    "裏ナンスカいせき2の電波": ["裏ナンスカいせき2", "裏ナンスカ遺跡2"],
    "ナンスカのオトメの電波": ["ナンスカのオトメ"],
    "コダマタウンのスカイウェーブ": ["コダマタウンのスカイウェーブ", "コダマスカイウェーブ"],
    "ドンブラー村のスカイウェーブ": ["ドンブラー村のスカイウェーブ", "ドンブラーのスカイウェーブ"],
    "ナンスカのスカイウェーブ": ["ナンスカのスカイウェーブ", "ナンスカスカイウェーブ"],
    "スバルのリビング": ["スバルのリビング"],
    "スバルの部屋": ["スバルの部屋", "スバルのへや"],
    "パソコンの電波": ["パソコンの電波"],
    "テレビの電波": ["テレビの電波"],
    "いいんちょうのへや": ["いいんちょうのへや", "委員長のへや", "委員長の部屋"],
    "オシャレタンスの電波": ["オシャレタンス"],
    "ゴン太のへや": ["ゴン太のへや", "ゴン太の部屋", "ゴン太の家"],
    "ごちゃごちゃハコの電波": ["ごちゃごちゃハコ"],
    "キザマロの部屋": ["キザマロの部屋", "キザマロのへや"],
    "ふみだいの電波": ["ふみだい"],
    "BIGWAVE": ["BIGWAVE"],
    "ワゴンセールの電波": ["ワゴンセール"],
    "あかポストの電波": ["あかポスト", "赤ポスト"],
    "オンスイプールの電波": ["オンスイプール"],
    "イヌごやの電波": ["イヌごや", "犬小屋"],
    "カンバンの電波": ["カンバンの電波"],
    "ヒルズ前どおり": ["ヒルズ前どおり"],
    "デンパひょうしきの電波": ["デンパひょうしき"],
    "メインディスプレイの電波": ["メインディスプレイ", "メガ・ディスプレイ"],
    "サブディスプレイの電波": ["サブディスプレイ", "エア・ディスプレイ"],
    "ショッピングプラザ": ["ショッピングプラザ"],
    "カンシカメラの電波": ["カンシカメラ"],
    "えいがかん": ["えいがかん", "映画館"],
    "いちゃいちゃシートの電波": ["いちゃいちゃシート"],
    "TKタワー1": ["TKタワー1"],
    "TKタワー2": ["TKタワー2", "TKアンテナ"],
    "びじゅつかん": ["びじゅつかん", "美術館"],
    "カンリシステムの電波": ["カンリシステム"],
    "ふるいそうがんきょうの電波": ["ふるいそうがんきょう", "古い双眼鏡"],
    "フンスイデンパの電波": ["フンスイデンパ", "ふんすいデンパ"],
    "ユキダルマの電波": ["ユキダルマ"],
    "リゾートホテル": ["リゾートホテル"],
    "スウィートルーム": ["スウィートルーム", "スイートルーム"],
    "てんがいベッドの電波": ["てんがいベッド"],
    "しゅくはくパネルの電波": ["しゅくはくパネル", "しゅくはくモニター"],
    "おみやげパネルの電波": ["おみやげパネル"],
    "グルメタウン": ["グルメタウン"],
    "きょだいてっぱんの電波": ["きょだいてっぱん"],
    "わすれさられたこおりのぞうの電波": ["わすれさられたこおりのぞう"],
    "ゲレンデ1": ["ゲレンデ1"],
    "ゲレンデ2": ["ゲレンデ2"],
    "こわれたリフトの電波": ["こわれたリフト", "壊れたリフト"],
    "クリスマスツリーの電波": ["クリスマスツリー"],
    "フランクフルトやの電波": ["フランクフルトや", "フランクフルト屋"],
    "ハウスセキュリティの電波": ["ハウスセキュリティ"],
    "クックドゥドゥルドゥの電波": ["クックドゥドゥルドゥ"],
    "ドッシーのいりえ": ["ドッシーのいりえ", "ドッシーの入り江"],
    "カンシひつじの電波": ["カンシひつじ"],
    "てんぼうだい": ["てんぼうだい", "展望台"],
    "そうがんきょうの電波": ["そうがんきょうの電波"],
    "ドンブラー湖1の電波": ["ドンブラー湖1", "ドンブラー湖の電波1", "ドンブラー湖の電波"],
    "ドンブラー湖2の電波": ["ドンブラー湖2", "ドンブラー湖の電波2", "しょくだいの電波"],
    "おうかんの電波": ["おうかんの電波", "オウのカンムリの電波"],
    "ちんぼつせんの電波": ["ちんぼつせん", "沈没船"],
    "ミスター・タコの電波": ["ミスター・タコ", "ミスタータコ"],
    "ムーのぞうの電波": ["ムーのぞう"],
    "でんりゅうイワの電波": ["でんりゅうイワ"],
    "ナンスカちじょうえ": ["ナンスカちじょうえ", "ナンスカ地上絵", "ナンスカのちじょうえ"],
    "アンモナイトの電波": ["アンモナイト"],
    "こだいトンボの電波": ["こだいトンボ"],
    "ナンスカいせき1": ["ナンスカいせき1", "ナンスカ遺跡1", "ナンスカの遺跡1", "ナンスカのいせき1"],
    "ナンスカいせき2": ["ナンスカいせき2", "ナンスカ遺跡2", "ナンスカの遺跡2", "ナンスカのいせき2"],
    "せいなるほのおの電波": ["せいなるほのお"],
    "バミューダラビリンス": ["バミューダラビリンス"],
    "オリヒメのアジトの電波": ["オリヒメのアジト", "オリヒメの基地"],
    "てんくうのだいかいだん": ["てんくうのだいかいだん", "てんくうのかいだん", "天空の大階段"],
    "ムーたいりく": ["ムーたいりく", "ムー大陸"],
    "シンカンのぞうの電波": ["シンカンのぞう"],
    "へいしの間": ["へいしの間"],
    "エランドの電波": ["エランドの電波"],
    "ゆりかごの間": ["ゆりかごの間"],
    "モンショウの電波": ["モンショウの電波"],
    "大神殿": ["大神殿"],
    "コダマタウン": ["コダマタウン"],
    "ロッポンドーヒルズ": ["ロッポンドーヒルズ"],
    "ヤエバリゾート": ["ヤエバリゾート"],
    "ドンブラー村": ["ドンブラー村", "ドンブラー湖のアイスクリーム屋"],
    "ナンスカ": ["ナンスカ"],
}

RULES = []
for area, als in ALIASES.items():
    for a in als:
        RULES.append((1 if a.startswith("裏") else 0, len(a), a, area))
RULES.sort(key=lambda x: (-x[0], -x[1]))

def match_area(text):
    t = norm(strip_md_links(text))
    if ":" in t or "：" in t:
        for part in reversed(re.split(r'[:：]', t)):
            for _, _, alias, area in RULES:
                if alias in part:
                    return area
    for _, _, alias, area in RULES:
        if alias in t:
            return area
    return None

def parse_tables(md_path):
    lines = open(md_path, encoding="utf-8").read().splitlines()
    tables = []
    cur_h = ""
    i = 0
    while i < len(lines):
        if lines[i].startswith("#"):
            cur_h = strip_md_links(lines[i].lstrip("#").strip())
        if i + 1 < len(lines) and lines[i].strip().startswith("|") and re.match(r'^\s*\|[\s:-]+\|', lines[i + 1]):
            headers = [c.strip() for c in lines[i].strip().strip("|").split("|")]
            rows = []
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                cols = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                rows.append(cols)
                i += 1
            tables.append((cur_h, headers, rows))
            continue
        i += 1
    return tables

data = defaultdict(lambda: {
    "viruses": [],
    "bosses": [],
    "cards": [],
    "hp": [],
    "abilities": [],
    "weapons": [],
    "kokou": [],
    "blank": [],
    "shops": [],
})
subevents_by_region = defaultdict(list)

# 1. ウイルス
for _, hdrs, rows in parse_tables(os.path.join(BASE, "ウイルス/_index.md")):
    if "ウイルス名" not in hdrs:
        continue
    for r in rows:
        if len(r) < 5 or not r[1]:
            continue
        vname, attr, locs, card = r[1], r[2], r[3], r[4]
        seen_a = set()
        for loc in re.split(r'<br\s*/?>', locs):
            loc = loc.strip()
            if not loc:
                continue
            a = match_area(loc)
            if a and (vname, loc) not in seen_a:
                seen_a.add((vname, loc))
                note = ""
                m_note = re.search(r'[(（]([^)）]+)[)）]', loc)
                if m_note:
                    note = m_note.group(1)
                data[a]["viruses"].append((vname, attr, card, note))

# 2. ボスキャラ
for _, hdrs, rows in parse_tables(os.path.join(BASE, "ボスキャラ/_index.md")):
    if "名前" not in hdrs:
        continue
    for r in rows:
        if len(r) < 4 or not r[1]:
            continue
        bname, loc, drop = r[1], r[2], r[3]
        a = match_area(loc)
        if a:
            loc_clean = re.sub(r'<br\s*/?>', ' ', loc).strip()
            data[a]["bosses"].append((bname, loc_clean, drop))

# 3. ライブラリ (fixed / random / gold / lock MW & shop/npc drops on map)
for sec, hdrs, rows in parse_tables(os.path.join(BASE, "ライブラリ/_index.md")):
    if "カード名" not in hdrs or "入手先" not in hdrs:
        continue
    ci, si = hdrs.index("カード名"), hdrs.index("入手先")
    ai = hdrs.index("属性") if "属性" in hdrs else -1
    cur_card, cur_attr = "", ""
    for r in rows:
        if len(r) <= max(ci, si):
            continue
        if r[ci]:
            cur_card = r[ci]
            cur_attr = r[ai] if ai != -1 and len(r) > ai else ""
        if not cur_card or not r[si]:
            continue
        for src in re.split(r'<br\s*/?>', r[si]):
            src_clean = strip_md_links(src).strip()
            if not src_clean:
                continue
            if src_clean.startswith(("(初)", "(敵)", "(暗)", "(ト)", "(サ)", "(通)", "(メ)", "(コ)", "(配)")):
                continue
            a = match_area(src_clean)
            if a:
                data[a]["cards"].append((cur_card, cur_attr, src_clean))

# 4. HPメモリ
for sec, hdrs, rows in parse_tables(os.path.join(BASE, "HPメモリ/_index.md")):
    if "サブイベント" in sec:
        continue
    for r in rows:
        if sec == "調べる" and len(r) >= 3 and r[0]:
            a = match_area(r[0])
            if a:
                note = re.sub(r'<br\s*/?>', ' / ', r[2]).strip()
                data[a]["hp"].append((f"+{r[1]}（調べる）", note))
        elif sec == "ミステリーウェーブ" and len(r) >= 3 and r[1]:
            a = match_area(r[1])
            if a:
                note = re.sub(r'<br\s*/?>', ' / ', r[1]).strip()
                data[a]["hp"].append((f"+{r[2]}（ミステリーウェーブ）", note))
        elif sec == "買う" and len(r) >= 3 and r[0]:
            a = match_area(r[0])
            if a:
                data[a]["hp"].append((f"+{r[1]}（ショップ購入）", r[2]))

# 5. アビリティ
for _, hdrs, rows in parse_tables(os.path.join(BASE, "アビリティ/_index.md")):
    if "アビリティ名" not in hdrs:
        continue
    cur_ab = ""
    for r in rows:
        if len(r) < 4:
            continue
        if r[0]:
            cur_ab = r[0]
        cost = r[1]
        for loc in re.split(r'<br\s*/?>', r[3]):
            loc_clean = strip_md_links(loc).strip()
            if not loc_clean or any(k in loc_clean for k in ("あんごうメール", "依頼報酬", "ウェーブコマンドカード", "シナリオ")):
                continue
            a = match_area(loc_clean)
            if a:
                label = f"{cur_ab}（消費P:{cost}）" if cost else cur_ab
                data[a]["abilities"].append((label, loc_clean))

# 6. ウォーロックの武器
for _, hdrs, rows in parse_tables(os.path.join(BASE, "ウォーロックの武器/_index.md")):
    if "武器名" not in hdrs:
        continue
    for r in rows:
        if len(r) < 6:
            continue
        loc_clean = strip_md_links(r[5]).strip()
        if any(k in loc_clean for k in ("あんごうメール", "初期装備", "エグゼWスロット")):
            continue
        a = match_area(loc_clean)
        if a:
            stats_s = f"AT:{r[1]} / RA:{r[2]} / CH:{r[3]}"
            data[a]["weapons"].append((r[0], stats_s, loc_clean))

# 7. ここうのカケラ
for _, hdrs, rows in parse_tables(os.path.join(BASE, "ここうのカケラ/_index.md")):
    if hdrs[0] != "番号":
        continue
    for r in rows:
        if len(r) < 2:
            continue
        a = match_area(r[1])
        if a:
            data[a]["kokou"].append((f"ここうのカケラ{r[0]}", r[1]))

# 8. ブランクカード
for sec, hdrs, rows in parse_tables(os.path.join(BASE, "ウェーブコマンドカード/_index.md")):
    if sec != "ブランクカード入手法":
        continue
    for r in rows:
        if len(r) < 3:
            continue
        a = match_area(r[1])
        if a:
            data[a]["blank"].append((f"ブランクカード#{r[0]}", strip_md_links(r[2])))

# 9. ショップ (parse side-by-side shop tables cleanly!)
for sec, hdrs, rows in parse_tables(os.path.join(BASE, "ショップ/_index.md")):
    if sec == "裏TKタワー2":
        items = []
        for r in rows[1:]:
            for ci in (0, 3, 6):
                if ci + 1 < len(r) and r[ci]:
                    card_rank = ["ゴールドカード", "プラチナカード", "ブラックカード"][ci // 3]
                    items.append(f"{r[ci]}（{r[ci+1]}z / {card_rank}）")
        if items:
            data["裏TKタワー2の電波"]["shops"].append(("スターカードショップ", items))
        continue

    # Detect shop header columns (every col with non-empty header text)
    shop_cols = []
    for ci, h in enumerate(hdrs):
        if h:
            # In BIGWAVE table, hdrs = ['', 'BIGWAVE'], data is col 0, 1
            if h == "BIGWAVE":
                shop_cols.append((0, "BIGWAVE"))
            else:
                shop_cols.append((ci - 1, h))
    for col_start, shop_name in shop_cols:
        a = match_area(shop_name)
        if not a:
            continue
        items = []
        for r in rows[1:]:
            if col_start + 1 < len(r) and r[col_start]:
                item_name = r[col_start]
                price = r[col_start + 1]
                items.append(f"{item_name}（{price}z）" if price else item_name)
        if items:
            label = "サブカードショップ" if sec == "サブカードショップ" else "ショップ"
            data[a]["shops"].append((f"{shop_name}（{label}）", items))

# 10. サブイベント
for sec, hdrs, rows in parse_tables(os.path.join(BASE, "サブイベント/_index.md")):
    if "人名" not in hdrs:
        continue
    for r in rows:
        if len(r) >= 4 and r[0]:
            subevents_by_region[sec].append((r[0], re.sub(r'<br\s*/?>', ' ', r[1]), strip_md_links(r[2]), re.sub(r'<br\s*/?>', ' ', r[3])))

# Node classification for SVG colors
def classify_node(name):
    if name.startswith("裏") or "ハザマ" in name or name in ("こわれたバスていの電波", "こわれたディスプレイの電波", "とまったふうしゃの電波", "ナンスカのオトメの電波"):
        return "hidden"
    if "スカイウェーブ" in name:
        return "sky"
    if name in ("バミューダラビリンス", "てんくうのだいかいだん", "ムーたいりく", "へいしの間", "ゆりかごの間", "大神殿"):
        return "hidden"
    if "電波" in name:
        return "wave"
    return "real"

NODE_STYLES = {
    "real":   {"fill": "#ffffff", "stroke": "#047857", "text": "#0f172a"},
    "wave":   {"fill": "#eff6ff", "stroke": "#2563eb", "text": "#1e3a8a"},
    "sky":    {"fill": "#ecfeff", "stroke": "#0891b2", "text": "#155e75"},
    "hidden": {"fill": "#f5f3ff", "stroke": "#7c3aed", "text": "#4c1d95"},
}

def text_px(s):
    w = 0
    for ch in s:
        w += 13.0 if ord(ch) > 127 else 7.6
    return w

def build_region_svg(region):
    tree = region["tree"]
    children = defaultdict(list)
    roots = []
    for name, parent in tree:
        if parent is None:
            roots.append(name)
        else:
            children[parent].append(name)

    # Compute depth and Y layout (tidy leaf-stacking tree)
    node_depth = {}
    node_y = {}
    row_cursor = [0]
    row_h = 38

    def layout(n, depth):
        node_depth[n] = depth
        ch = children[n]
        if not ch:
            node_y[n] = row_cursor[0] * row_h + 24
            row_cursor[0] += 1
        else:
            for c in ch:
                layout(c, depth + 1)
            node_y[n] = (node_y[ch[0]] + node_y[ch[-1]]) / 2.0

    for rt in roots:
        layout(rt, 0)

    # Compute X column widths per depth
    max_depth = max(node_depth.values())
    col_w = {}
    for d in range(max_depth + 1):
        names_at_d = [n for n, dp in node_depth.items() if dp == d]
        col_w[d] = max(110, max(int(text_px(n)) + 30 for n in names_at_d))

    col_x = {}
    cur_x = 16
    gap_x = 34
    for d in range(max_depth + 1):
        col_x[d] = cur_x
        cur_x += col_w[d] + gap_x

    svg_w = cur_x - gap_x + 18
    svg_h = max(120, row_cursor[0] * row_h + 26)
    node_h = 28

    parts = []
    parts.append(f'<div class="sf-map-wrap">')
    parts.append(f'<svg viewBox="0 0 {svg_w} {svg_h}" style="min-width:{min(svg_w, 720)}px" role="group" aria-label="{html.escape(region["title"])}のエリア接続マップ">')

    # Edges first
    for name, parent in tree:
        if parent is None:
            continue
        pd = node_depth[parent]
        cd = node_depth[name]
        x1 = col_x[pd] + col_w[pd]
        y1 = node_y[parent]
        x2 = col_x[cd]
        y2 = node_y[name]
        mx = (x1 + x2) / 2.0
        parts.append(
            f'<path d="M {x1:.1f} {y1:.1f} C {mx:.1f} {y1:.1f}, {mx:.1f} {y2:.1f}, {x2:.1f} {y2:.1f}" '
            f'fill="none" stroke="#94a3b8" stroke-width="1.6" />'
        )

    # Nodes
    for name, _ in tree:
        d = node_depth[name]
        x = col_x[d]
        y = node_y[name] - node_h / 2.0
        w = col_w[d]
        kind = classify_node(name)
        st = NODE_STYLES[kind]
        anc = hugo_anchor(name)
        has_boss = len(data[name]["bosses"]) > 0
        has_shop = len(data[name]["shops"]) > 0
        parts.append(f'<a class="sf-map-node" href="#{html.escape(anc)}">')
        parts.append(
            f'<rect x="{x}" y="{y:.1f}" width="{w}" height="{node_h}" rx="6" '
            f'fill="{st["fill"]}" stroke="{st["stroke"]}" stroke-width="1.5" />'
        )
        parts.append(
            f'<text x="{x + 10}" y="{node_y[name] + 4.5:.1f}" font-size="12.5" font-weight="600" '
            f'fill="{st["text"]}">{html.escape(name)}</text>'
        )
        dot_x = x + w - 8
        if has_boss:
            parts.append(f'<circle cx="{dot_x}" cy="{y + 7:.1f}" r="4" fill="#dc2626"><title>ボス出現</title></circle>')
            dot_x -= 10
        if has_shop:
            parts.append(f'<circle cx="{dot_x}" cy="{y + 7:.1f}" r="4" fill="#d97706"><title>ショップあり</title></circle>')
        parts.append('</a>')

    parts.append('</svg>')
    parts.append(
        '<div class="sf-map-legend">'
        '<span class="sf-map-legend__item"><span class="sf-map-legend__swatch" style="background:#ffffff;border-color:#047857"></span>現実世界</span>'
        '<span class="sf-map-legend__item"><span class="sf-map-legend__swatch" style="background:#eff6ff;border-color:#2563eb"></span>電波世界</span>'
        '<span class="sf-map-legend__item"><span class="sf-map-legend__swatch" style="background:#ecfeff;border-color:#0891b2"></span>スカイウェーブ</span>'
        '<span class="sf-map-legend__item"><span class="sf-map-legend__swatch" style="background:#f5f3ff;border-color:#7c3aed"></span>裏・隠し／ムー大陸</span>'
        '<span class="sf-map-legend__item"><span class="sf-map-legend__swatch" style="background:#dc2626;border-radius:50%"></span>ボス出現</span>'
        '<span class="sf-map-legend__item"><span class="sf-map-legend__swatch" style="background:#d97706;border-radius:50%"></span>ショップあり</span>'
        '</div>'
    )
    parts.append('</div>')
    return "\n".join(parts)

def build_world_svg():
    # High-level clickable world overview diagram
    nodes = [
        ("コダマタウン", 20, 120, 150, "real", "コダマタウン/"),
        ("ロッポンドーヒルズ", 220, 30, 175, "real", "ロッポンドーヒルズ/"),
        ("ヤエバリゾート", 220, 82, 175, "real", "ヤエバリゾート/"),
        ("ドンブラー村", 220, 134, 175, "sky", "ドンブラー村/"),
        ("ナンスカ", 220, 186, 175, "sky", "ナンスカ/"),
        ("バミューダラビリンス・ムー大陸", 450, 134, 245, "hidden", "バミューダラビリンス-ムー大陸/"),
        ("裏エリア・じげんのハザマ", 220, 246, 225, "hidden", "裏エリア-じげんのハザマ/"),
    ]
    pos = {n[0]: (n[1], n[2], n[3]) for n in nodes}
    edges = [
        ("コダマタウン", "ロッポンドーヒルズ", "バス"),
        ("コダマタウン", "ヤエバリゾート", "バス"),
        ("コダマタウン", "ドンブラー村", "スカイウェーブ"),
        ("コダマタウン", "ナンスカ", "スカイウェーブ"),
        ("コダマタウン", "裏エリア・じげんのハザマ", "クリア後"),
        ("ドンブラー村", "バミューダラビリンス・ムー大陸", "スカイウェーブ"),
        ("ナンスカ", "バミューダラビリンス・ムー大陸", ""),
    ]
    h = 34
    parts = ['<div class="sf-map-wrap">', '<svg viewBox="0 0 720 300" role="group" aria-label="流星のロックマン2 ワールド接続マップ">']
    for src, dst, _ in edges:
        x1, y1, w1 = pos[src]
        x2, y2, w2 = pos[dst]
        sx, sy = x1 + w1, y1 + h / 2
        ex, ey = x2, y2 + h / 2
        mx = (sx + ex) / 2
        parts.append(f'<path d="M {sx} {sy} C {mx} {sy}, {mx} {ey}, {ex} {ey}" fill="none" stroke="#94a3b8" stroke-width="1.8" />')
    for label, x, y, w, kind, href in nodes:
        st = NODE_STYLES[kind]
        parts.append(f'<a class="sf-map-node" href="{href}">')
        parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="{st["fill"]}" stroke="{st["stroke"]}" stroke-width="1.7" />')
        parts.append(f'<text x="{x + 12}" y="{y + 21.5}" font-size="13" font-weight="700" fill="{st["text"]}">{html.escape(label)}</text>')
        parts.append('</a>')
    parts.append('</svg>')
    parts.append(
        '<div class="sf-map-legend">'
        '<span class="sf-map-legend__item">※各地域ボックスをクリックすると、エリア別詳細マップ（ウイルス・ボス・入手アイテム逆引き）へ移動します。</span>'
        '</div>'
    )
    parts.append('</div>')
    return "\n".join(parts)

# Generate each region page
for reg in REGIONS:
    rdir = os.path.join(BASE, "マップ", reg["slug"])
    os.makedirs(rdir, exist_ok=True)
    areas = [n for n, _ in reg["tree"]]
    parent_map = {n: p for n, p in reg["tree"]}
    child_map = defaultdict(list)
    for n, p in reg["tree"]:
        if p:
            child_map[p].append(n)
    ext_map = defaultdict(list)
    for src, dst, href in reg["external_links"]:
        ext_map[src].append((dst, href))

    lines = [
        "---",
        f'title: "{reg["title"]}"',
        f'seoTitle: "{reg["seoTitle"]}"',
        f'description: "{reg["desc"]}"',
        'date: 2027-01-01T18:30:00+09:00',
        'lastmod: 2027-01-01T18:30:00+09:00',
        f'slug: "{reg["slug"]}"',
        "draft: false",
        'tableTools: "filter"',
        f'weight: {reg["weight"]}',
        "---",
        f'# {reg["title"]}のマップ攻略',
        "",
        f'『流星のロックマン2』の**{reg["title"]}**エリアの接続図と、サイト内の既存データベース（ウイルス・ボス・ライブラリ・HPメモリ・アビリティ・武器・ショップ等）をエリア別に逆引きした攻略まとめです。',
        "",
        "[← 全マップ一覧へ戻る](docs/マップ)",
        "",
        "## エリア接続図",
        "",
        "各エリア名をクリックすると、このページ内の詳細セクションへ移動します。",
        "",
        build_region_svg(reg),
        "",
        "## エリア別サマリー",
        "",
        "|エリア|出現ボス|主な入手アイテム|ウイルス数|",
        "|---|---|---|---|",
    ]

    for a in areas:
        d = data[a]
        anc = hugo_anchor(a)
        boss_txt = " / ".join(b[0] for b in d["bosses"][:3]) + (" 他" if len(d["bosses"]) > 3 else "") if d["bosses"] else "—"
        item_bits = []
        if d["hp"]:
            item_bits.append(f"HPメモリ×{len(d['hp'])}")
        if d["kokou"]:
            item_bits.append(d["kokou"][0][0])
        if d["blank"]:
            item_bits.append("ブランクカード")
        if d["weapons"]:
            item_bits.append(f"武器×{len(d['weapons'])}")
        if d["abilities"]:
            item_bits.append(f"アビリティ×{len(d['abilities'])}")
        if d["cards"]:
            item_bits.append(f"カード×{len(d['cards'])}")
        if d["shops"]:
            item_bits.append("ショップ")
        item_txt = " / ".join(item_bits) if item_bits else "—"
        v_txt = f"{len(d['viruses'])}種" if d["viruses"] else "—"
        lines.append(f"|[{a}](#{anc})|{boss_txt}|{item_txt}|{v_txt}|")

    lines.extend(["", "## 各エリアの詳細データ", ""])

    for a in areas:
        d = data[a]
        lines.append(f"### {a}")
        badges = []
        if d["bosses"]:
            badges.append('<span class="sf-area-badge sf-area-badge--boss">ボス出現</span>')
        if d["shops"]:
            badges.append('<span class="sf-area-badge sf-area-badge--shop">ショップあり</span>')
        if parent_map[a]:
            p = parent_map[a]
            badges.append(f'<span class="sf-area-badge">接続元: {html.escape(p)}</span>')
        if badges:
            lines.append('<div class="sf-area-badges">' + "".join(badges) + '</div>')
            lines.append("")

        # Connections
        conn_bits = []
        if parent_map[a]:
            p = parent_map[a]
            conn_bits.append(f"接続元: [{p}](#{hugo_anchor(p)})")
        if child_map[a]:
            ch_links = " / ".join(f"[{c}](#{hugo_anchor(c)})" for c in child_map[a])
            conn_bits.append(f"接続先: {ch_links}")
        if ext_map[a]:
            ex_links = " / ".join(f"[{dst}]({href})" for dst, href in ext_map[a])
            conn_bits.append(f"他地域へ: {ex_links}")
        if conn_bits:
            lines.append("- " + " ｜ ".join(conn_bits))

        has_any = any(d[k] for k in ("bosses", "hp", "kokou", "blank", "weapons", "abilities", "cards", "shops", "viruses"))
        if not has_any:
            lines.append("- ※現時点では接続情報のみ掲載しています（出現ウイルス・ミステリーデータ等の情報提供はページ下部フォームから歓迎しています）。")
            lines.append("")
            continue

        if d["bosses"]:
            lines.append("")
            lines.append("**出現ボス**（詳細は [ボスキャラ一覧](docs/ボスキャラ)）")
            for bname, bloc, bdrop in d["bosses"]:
                lines.append(f"- **{bname}**（{bloc}）— ドロップ: {bdrop}")

        items_out = []
        for label, note in d["kokou"]:
            items_out.append(f"**{label}**: {note}（[ここうのカケラ](docs/ここうのカケラ)）")
        for label, note in d["blank"]:
            items_out.append(f"**{label}**: {note}（[ウェーブコマンドカード](docs/ウェーブコマンドカード)）")
        for label, note in d["hp"]:
            items_out.append(f"**HPメモリ {label}**: {note}（[HPメモリ](docs/HPメモリ)）")
        for wname, wstat, wloc in d["weapons"]:
            items_out.append(f"**武器「{wname}」**（{wstat}）: {wloc}（[ウォーロックの武器](docs/ウォーロックの武器)）")
        for ab_label, ab_loc in d["abilities"]:
            items_out.append(f"**アビリティ「{ab_label}」**: {ab_loc}（[アビリティ](docs/アビリティ)）")
        for cname, cattr, csrc in d["cards"]:
            attr_s = f"[{cattr}]" if cattr else ""
            items_out.append(f"**カード「{cname}」**{attr_s}: {csrc}（[ライブラリ](docs/ライブラリ)）")

        if items_out:
            lines.append("")
            lines.append("**入手アイテム・ミステリーウェーブ**")
            for it in items_out:
                lines.append(f"- {it}")

        if d["shops"]:
            lines.append("")
            lines.append("**ショップ品揃え**（詳細は [ショップ一覧](docs/ショップ)）")
            for sname, sitems in d["shops"]:
                lines.append(f"- **{sname}**: " + "、".join(sitems))

        if d["viruses"]:
            lines.append("")
            lines.append("**出現ウイルス**（詳細は [ウイルス一覧](docs/ウイルス)）")
            lines.append("")
            lines.append("|ウイルス名|属性|入手カード|備考|")
            lines.append("|---|---|---|---|")
            for vname, vattr, vcard, vnote in d["viruses"]:
                lines.append(f"|{vname}|{vattr}|{vcard}|{vnote}|")

        lines.append("")

    # Regional subevents if any
    sub_reg = reg["subevent_region"]
    if sub_reg and subevents_by_region[sub_reg]:
        lines.extend([
            f"## {reg['title']}のサブイベント（依頼）",
            "",
            "詳細は [サブイベント一覧](docs/サブイベント) をご覧ください。",
            "",
            "|人名|解決法|報酬|発生時期|",
            "|---|---|---|---|",
        ])
        for pname, sol, rew, tim in subevents_by_region[sub_reg]:
            lines.append(f"|{pname}|{sol}|{rew}|{tim}|")
        lines.append("")

    lines.append("---")
    lines.append("[← 全マップ一覧へ戻る](docs/マップ)")
    open(os.path.join(rdir, "_index.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print(f"Generated ryusei2 region page: {reg['slug']} ({len(areas)} areas)")

# Update hub page マップ/_index.md
hub_lines = [
    "---",
    'title: "マップ"',
    'seoTitle: "【流星のロックマン2】マップ・エリア攻略一覧（裏エリア・次元の狭間・ムー大陸）｜CHIPCOM"',
    'description: "『流星のロックマン2』の全エリアマップ接続図と地域別逆引き攻略まとめ。コダマタウン、ロッポンドーヒルズ、ヤエバリゾート、ドンブラー村、ナンスカ、ムー大陸、じげんのハザマ・裏エリアを網羅。"',
    "date: 2025-11-29T20:57:29+09:00",
    "lastmod: 2027-01-01T18:30:00+09:00",
    'slug: "マップ"',
    "draft: false",
    "weight: 240",
    "---",
    "# マップ・エリア攻略一覧",
    "",
    "『流星のロックマン2』の全エリア接続構造と、地域別の出現ウイルス・ボス・ミステリーウェーブ・HPメモリ・ショップ逆引き攻略まとめです。",
    "",
    "## ワールド接続図",
    "",
    build_world_svg(),
    "",
    "## 地域別エリア攻略",
    "",
    '<div class="sf-region-grid">',
]

for reg in REGIONS:
    areas = [n for n, _ in reg["tree"]]
    b_cnt = sum(len(data[a]["bosses"]) for a in areas)
    v_cnt = sum(len(data[a]["viruses"]) for a in areas)
    i_cnt = sum(len(data[a]["hp"]) + len(data[a]["cards"]) + len(data[a]["weapons"]) + len(data[a]["abilities"]) + len(data[a]["kokou"]) + len(data[a]["blank"]) for a in areas)
    hub_lines.append(
        f'<a class="sf-region-card" href="{reg["slug"]}/">'
        f'<span class="sf-region-card__title">{html.escape(reg["title"])}</span>'
        f'<span class="sf-region-card__meta">{len(areas)}エリア / ボス{b_cnt}件 / ウイルス{v_cnt}件 / 入手情報{i_cnt}件</span>'
        f'<span class="sf-region-card__desc">{html.escape(reg["summary"])}</span>'
        f'</a>'
    )

hub_lines.append("</div>")
hub_lines.append("")
hub_lines.append("## 全エリア接続ツリー（一覧）")
hub_lines.append("")

# Preserve concise tree reference per region
for reg in REGIONS:
    hub_lines.append(f'### [{reg["title"]}]({reg["slug"]}/)')
    hub_lines.append("```")
    children = defaultdict(list)
    roots = []
    for n, p in reg["tree"]:
        if p is None:
            roots.append(n)
        else:
            children[p].append(n)
    def dump_tree(node, prefix="", is_last=True, is_root=False):
        if is_root:
            hub_lines.append(f" {node}")
            next_prefix = " "
        else:
            branch = "┗ " if is_last else "┣ "
            hub_lines.append(f"{prefix}{branch}{node}")
            next_prefix = prefix + ("  " if is_last else "┃ ")
        ch = children[node]
        for idx, c in enumerate(ch):
            dump_tree(c, next_prefix, idx == len(ch) - 1, False)
    for rt in roots:
        dump_tree(rt, "", True, True)
    hub_lines.append("```")
    hub_lines.append("")

open(os.path.join(BASE, "マップ/_index.md"), "w", encoding="utf-8").write("\n".join(hub_lines))
print("Updated ryusei2 マップ/_index.md successfully")
