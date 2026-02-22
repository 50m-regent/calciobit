from __future__ import annotations
from dataclasses import dataclass
from enum import Flag, auto


class PracticeFlag(Flag):
    VIDEO_ANALYSIS = auto()  # ビデオ研究
    MAN_TO_MAN = auto()  # マンツーマン
    PRESS = auto()  # プレス
    COUNTER = auto()  # カウンター
    MINI_GAME = auto()  # ミニゲーム
    LINE_CONTROL = auto()  # ラインコントロール
    SET_PIECE = auto()  # セットプレー
    DRIBBLE = auto()  # ドリブル
    PLACE_KICK = auto()  # プレースキック
    SHOOT = auto()  # シュート
    PASS = auto()  # パス
    LIFTING = auto()  # リフティング
    SLIDING = auto()  # スライディング
    HEADING = auto()  # ヘディング
    RUNNING = auto()  # ランニング
    WEIGHT = auto()  # ウェイト
    KICK = auto()  # キック
    DASH = auto()  # ダッシュ
    AGILITY = auto()  # アジリティ
    AEROBICS = auto()  # エアロビクス
    STRETCH = auto()  # ストレッチ
    AROMATHERAPY = auto()  # アロマテラピー
    ZEN_MEDITATION = auto()  # 座禅
    AUTOGRAPH_SESSION = auto()  # サイン会
    PK_PRACTICE = auto()  # PK練習
    AIKIDO = auto()  # 合気道
    IMAGE_TRAINING = auto()  # イメージトレーニング
    MEETING = auto()  # ミーティング
    HOT_SPRING = auto()  # 温泉
    MINI_CAMP = auto()  # ミニキャンプ
    CALCIOBIT = auto()  # カルチョビット
    KARAOKE = auto()  # カラオケ


PRACTICE2NAME = {
    PracticeFlag.VIDEO_ANALYSIS: "\033[1;32mビデオ研究\033[0m",
    PracticeFlag.MAN_TO_MAN: "\033[1;32mマンツーマン\033[0m",
    PracticeFlag.PRESS: "\033[1;32mプレス\033[0m",
    PracticeFlag.COUNTER: "\033[1;32mカウンター\033[0m",
    PracticeFlag.MINI_GAME: "\033[1;32mミニゲーム\033[0m",
    PracticeFlag.LINE_CONTROL: "\033[1;32mラインコントロール\033[0m",
    PracticeFlag.SET_PIECE: "\033[1;32mセットプレー\033[0m",
    PracticeFlag.DRIBBLE: "\033[1;31mドリブル\033[0m",
    PracticeFlag.PLACE_KICK: "\033[1;31mプレースキック\033[0m",
    PracticeFlag.SHOOT: "\033[1;31mシュート\033[0m",
    PracticeFlag.PASS: "\033[1;31mパス\033[0m",
    PracticeFlag.LIFTING: "\033[1;31mリフティング\033[0m",
    PracticeFlag.SLIDING: "\033[1;31mスライディング\033[0m",
    PracticeFlag.HEADING: "\033[1;31mヘディング\033[0m",
    PracticeFlag.RUNNING: "\033[1;34mランニング\033[0m",
    PracticeFlag.WEIGHT: "\033[1;34mウェイト\033[0m",
    PracticeFlag.KICK: "\033[1;34mキック\033[0m",
    PracticeFlag.DASH: "\033[1;34mダッシュ\033[0m",
    PracticeFlag.AGILITY: "\033[1;34mアジリティ\033[0m",
    PracticeFlag.AEROBICS: "\033[1;34mエアロビクス\033[0m",
    PracticeFlag.STRETCH: "\033[1;34mストレッチ\033[0m",
    PracticeFlag.AROMATHERAPY: "\033[1;33mアロマテラピー\033[0m",
    PracticeFlag.ZEN_MEDITATION: "\033[1;33m座禅\033[0m",
    PracticeFlag.AUTOGRAPH_SESSION: "\033[1;33mサイン会\033[0m",
    PracticeFlag.PK_PRACTICE: "\033[1;33mPK練習\033[0m",
    PracticeFlag.AIKIDO: "\033[1;33m合気道\033[0m",
    PracticeFlag.IMAGE_TRAINING: "\033[1;33mイメージトレーニング\033[0m",
    PracticeFlag.MEETING: "\033[1;33mミーティング\033[0m",
    PracticeFlag.HOT_SPRING: "\033[1;33m温泉\033[0m",
    PracticeFlag.MINI_CAMP: "\033[1;33mミニキャンプ\033[0m",
    PracticeFlag.CALCIOBIT: "\033[1;33mカルチョビット\033[0m",
    PracticeFlag.KARAOKE: "\033[1;33mカラオケ\033[0m",
}


@dataclass
class PracticeStatus:
    kick: int = 0
    speed: int = 0
    stamina: int = 0
    technique: int = 0
    physical: int = 0
    jump: int = 0
    mental: int = 0

    def __add__(self, other: PracticeStatus) -> PracticeStatus:
        return PracticeStatus(
            kick=self.kick + other.kick,
            speed=self.speed + other.speed,
            stamina=self.stamina + other.stamina,
            technique=self.technique + other.technique,
            physical=self.physical + other.physical,
            jump=self.jump + other.jump,
            mental=self.mental + other.mental,
        )

    def __str__(self) -> str:
        return f"{self.kick}, {self.speed}, {self.stamina}, {self.technique}, {self.physical}, {self.jump}, {self.mental}"

    def __lt__(self, other: PracticeStatus) -> bool:
        return (
            self.kick < other.kick
            or self.speed < other.speed
            or self.stamina < other.stamina
            or self.technique < other.technique
            or self.physical < other.physical
            or self.jump < other.jump
            or self.mental < other.mental
        )


@dataclass
class Practice:
    names: list[str]
    flag: int
    status: PracticeStatus

    def __contains__(self, other: Practice) -> bool:
        return self.flag & other.flag == other.flag

    def __and__(self, other: Practice) -> int:
        return self.flag & other.flag

    def __or__(self, other: Practice) -> Practice:
        return Practice(
            names=self.names + other.names,
            flag=self.flag | other.flag,
            status=self.status + other.status,
        )

    def __lt__(self, other: Practice) -> bool:
        min1 = min(
            self.status.kick,
            self.status.speed,
            self.status.stamina,
            self.status.technique,
            self.status.physical,
            self.status.jump,
            self.status.mental,
        )
        min2 = min(
            other.status.kick,
            other.status.speed,
            other.status.stamina,
            other.status.technique,
            other.status.physical,
            other.status.jump,
            other.status.mental,
        )
        if min1 == min2:
            return sum(
                (
                    self.status.kick,
                    self.status.speed,
                    self.status.stamina,
                    self.status.technique,
                    self.status.physical,
                    self.status.jump,
                    self.status.mental,
                )
            ) < sum(
                (
                    other.status.kick,
                    other.status.speed,
                    other.status.stamina,
                    other.status.technique,
                    other.status.physical,
                    other.status.jump,
                    other.status.mental,
                )
            )
        return min1 < min2

    def __str__(self) -> str:
        ret = ""
        for practice in self.names:
            ret += f"{practice}: ({', '.join(PRACTICE2NAME[p] for p in PRACTICE2NAME if p.value & PRACTICES[practice].flag == p.value)}) {PRACTICES[practice].status}\n"
        for practice in PRACTICE2NAME:
            if practice.value & self.flag == 0:
                ret += f"{PRACTICE2NAME[practice]}\n"
                if PRACTICE2NAME[practice] in CARDS:
                    ret += f"{CARDS[PRACTICE2NAME[practice]].status}\n"
                    self.status += CARDS[PRACTICE2NAME[practice]].status
        return f"{ret}{self.status}"


CARDS = {
    "\033[1;32mビデオ研究\033[0m": Practice(
        names=["\033[1;32mビデオ研究\033[0m"],
        flag=PracticeFlag.VIDEO_ANALYSIS.value,
        status=PracticeStatus(kick=1, mental=1),
    ),
    "\033[1;32mマンツーマン\033[0m": Practice(
        names=["\033[1;32mマンツーマン\033[0m"],
        flag=PracticeFlag.MAN_TO_MAN.value,
        status=PracticeStatus(stamina=2, physical=2),
    ),
    "\033[1;32mプレス\033[0m": Practice(
        names=["\033[1;32mプレス\033[0m"],
        flag=PracticeFlag.PRESS.value,
        status=PracticeStatus(speed=2, technique=1),
    ),
    "\033[1;32mカウンター\033[0m": Practice(
        names=["\033[1;32mカウンター\033[0m"],
        flag=PracticeFlag.COUNTER.value,
        status=PracticeStatus(speed=2, stamina=1, technique=1),
    ),
    "\033[1;32mミニゲーム\033[0m": Practice(
        names=["\033[1;32mミニゲーム\033[0m"],
        flag=PracticeFlag.MINI_GAME.value,
        status=PracticeStatus(kick=1, technique=1, jump=2),
    ),
    "\033[1;32mラインコントロール\033[0m": Practice(
        names=["\033[1;32mラインコントロール\033[0m"],
        flag=PracticeFlag.LINE_CONTROL.value,
        status=PracticeStatus(stamina=2, mental=2),
    ),
    "\033[1;32mセットプレー\033[0m": Practice(
        names=["\033[1;32mセットプレー\033[0m"],
        flag=PracticeFlag.SET_PIECE.value,
        status=PracticeStatus(kick=1, mental=2),
    ),
    "\033[1;31mドリブル\033[0m": Practice(
        names=["\033[1;31mドリブル\033[0m"],
        flag=PracticeFlag.DRIBBLE.value,
        status=PracticeStatus(speed=3, stamina=2, technique=2),
    ),
    "\033[1;31mプレースキック\033[0m": Practice(
        names=["\033[1;31mプレースキック\033[0m"],
        flag=PracticeFlag.PLACE_KICK.value,
        status=PracticeStatus(kick=4, mental=2),
    ),
    "\033[1;31mシュート\033[0m": Practice(
        names=["\033[1;31mシュート\033[0m"],
        flag=PracticeFlag.SHOOT.value,
        status=PracticeStatus(kick=4, technique=1),
    ),
    "\033[1;31mパス\033[0m": Practice(
        names=["\033[1;31mパス\033[0m"],
        flag=PracticeFlag.PASS.value,
        status=PracticeStatus(speed=3, technique=3),
    ),
    "\033[1;31mリフティング\033[0m": Practice(
        names=["\033[1;31mリフティング\033[0m"],
        flag=PracticeFlag.LIFTING.value,
        status=PracticeStatus(technique=4),
    ),
    "\033[1;31mスライディング\033[0m": Practice(
        names=["\033[1;31mスライディング\033[0m"],
        flag=PracticeFlag.SLIDING.value,
        status=PracticeStatus(kick=1, technique=2, physical=3),
    ),
    "\033[1;31mヘディング\033[0m": Practice(
        names=["\033[1;31mヘディング\033[0m"],
        flag=PracticeFlag.HEADING.value,
        status=PracticeStatus(kick=2, jump=7),
    ),
    "\033[1;34mランニング\033[0m": Practice(
        names=["\033[1;34mランニング\033[0m"],
        flag=PracticeFlag.RUNNING.value,
        status=PracticeStatus(speed=3, stamina=6, mental=1),
    ),
    "\033[1;34mウェイト\033[0m": Practice(
        names=["\033[1;34mウェイト\033[0m"],
        flag=PracticeFlag.WEIGHT.value,
        status=PracticeStatus(kick=2, technique=1, physical=4),
    ),
    "\033[1;34mキック\033[0m": Practice(
        names=["\033[1;34mキック\033[0m"],
        flag=PracticeFlag.KICK.value,
        status=PracticeStatus(kick=2, technique=1, physical=4),
    ),
    "\033[1;34mダッシュ\033[0m": Practice(
        names=["\033[1;34mダッシュ\033[0m"],
        flag=PracticeFlag.DASH.value,
        status=PracticeStatus(kick=1, speed=6, jump=3),
    ),
    "\033[1;34mアジリティ\033[0m": Practice(
        names=["\033[1;34mアジリティ\033[0m"],
        flag=PracticeFlag.AGILITY.value,
        status=PracticeStatus(speed=3, technique=1, jump=4),
    ),
    "\033[1;34mエアロビクス\033[0m": Practice(
        names=["\033[1;34mエアロビクス\033[0m"],
        flag=PracticeFlag.AEROBICS.value,
        status=PracticeStatus(stamina=4, technique=2, physical=2),
    ),
    "\033[1;34mストレッチ\033[0m": Practice(
        names=["\033[1;34mストレッチ\033[0m"],
        flag=PracticeFlag.STRETCH.value,
        status=PracticeStatus(speed=4, physical=4, jump=2),
    ),
    "\033[1;33m座禅\033[0m": Practice(
        names=["\033[1;33m座禅\033[0m"],
        flag=PracticeFlag.ZEN_MEDITATION.value,
        status=PracticeStatus(stamina=1, mental=6),
    ),
    "\033[1;33mサイン会\033[0m": Practice(
        names=["\033[1;33mサイン会\033[0m"],
        flag=PracticeFlag.AUTOGRAPH_SESSION.value,
        status=PracticeStatus(kick=1, mental=5),
    ),
    "\033[1;33mPK練習\033[0m": Practice(
        names=["\033[1;33mPK練習\033[0m"],
        flag=PracticeFlag.PK_PRACTICE.value,
        status=PracticeStatus(kick=2, mental=4),
    ),
    "\033[1;33m合気道\033[0m": Practice(
        names=["\033[1;33m合気道\033[0m"],
        flag=PracticeFlag.AIKIDO.value,
        status=PracticeStatus(technique=1, mental=4),
    ),
    "\033[1;33mイメージトレーニング\033[0m": Practice(
        names=["\033[1;33mイメージトレーニング\033[0m"],
        flag=PracticeFlag.IMAGE_TRAINING.value,
        status=PracticeStatus(technique=1, jump=2, mental=2),
    ),
    "\033[1;33mミーティング\033[0m": Practice(
        names=["\033[1;33mミーティング\033[0m"],
        flag=PracticeFlag.MEETING.value,
        status=PracticeStatus(stamina=1, mental=4),
    ),
    "\033[1;33m温泉\033[0m": Practice(
        names=["\033[1;33m温泉\033[0m"],
        flag=PracticeFlag.HOT_SPRING.value,
        status=PracticeStatus(physical=3, mental=2),
    ),
    "\033[1;33mミニキャンプ\033[0m": Practice(
        names=["\033[1;33mミニキャンプ\033[0m"],
        flag=PracticeFlag.MINI_CAMP.value,
        status=PracticeStatus(speed=2, stamina=2, mental=2),
    ),
    "\033[1;33mカルチョビット\033[0m": Practice(
        names=["\033[1;33mカルチョビット\033[0m"],
        flag=PracticeFlag.CALCIOBIT.value,
        status=PracticeStatus(technique=1, mental=2),
    ),
    "\033[1;33mカラオケ\033[0m": Practice(
        names=["\033[1;33mカラオケ\033[0m"],
        flag=PracticeFlag.KARAOKE.value,
        status=PracticeStatus(technique=1, mental=3),
    ),
}


PRACTICES = {
    "野人": Practice(
        names=["野人"],
        flag=PracticeFlag.RUNNING.value
        | PracticeFlag.DASH.value
        | PracticeFlag.AEROBICS.value,
        status=PracticeStatus(speed=20, stamina=20, mental=-2),
    ),
    "肉体改造": Practice(
        names=["肉体改造"],
        flag=PracticeFlag.WEIGHT.value
        | PracticeFlag.DASH.value
        | PracticeFlag.STRETCH.value,
        status=PracticeStatus(kick=5, speed=10, physical=8, jump=10),
    ),
    "執念のクリア": Practice(
        names=["執念のクリア"],
        flag=PracticeFlag.HEADING.value
        | PracticeFlag.STRETCH.value
        | PracticeFlag.AIKIDO.value,
        status=PracticeStatus(speed=6, technique=2, physical=4, jump=10, mental=10),
    ),
    "マルセイユルーレット": Practice(
        names=["マルセイユルーレット"],
        flag=PracticeFlag.STRETCH.value
        | PracticeFlag.AGILITY.value
        | PracticeFlag.CALCIOBIT.value,
        status=PracticeStatus(speed=12, stamina=4, technique=4, physical=8, mental=4),
    ),
    "エースキラー": Practice(
        names=["エースキラー"],
        flag=PracticeFlag.MAN_TO_MAN.value
        | PracticeFlag.SLIDING.value
        | PracticeFlag.DASH.value,
        status=PracticeStatus(speed=12, stamina=6, technique=2, physical=10),
    ),
    "タフネスダイナモ": Practice(
        names=["タフネスダイナモ"],
        flag=PracticeFlag.PRESS.value
        | PracticeFlag.RUNNING.value
        | PracticeFlag.AGILITY.value,
        status=PracticeStatus(speed=10, stamina=14, technique=5),
    ),
    "怒濤の全員攻撃": Practice(
        names=["怒濤の全員攻撃"],
        flag=PracticeFlag.DRIBBLE.value
        | PracticeFlag.PASS.value
        | PracticeFlag.AUTOGRAPH_SESSION.value,
        status=PracticeStatus(kick=3, speed=10, stamina=6, technique=4, jump=6),
    ),
    "変幻ドリブラー": Practice(
        names=["変幻ドリブラー"],
        flag=PracticeFlag.DRIBBLE.value
        | PracticeFlag.LIFTING.value
        | PracticeFlag.AEROBICS.value,
        status=PracticeStatus(speed=14, stamina=6, technique=7),
    ),
    "ボンバーヘッド": Practice(
        names=["ボンバーヘッド"],
        flag=PracticeFlag.MAN_TO_MAN.value
        | PracticeFlag.HEADING.value
        | PracticeFlag.MINI_CAMP.value,
        status=PracticeStatus(kick=5, stamina=4, jump=12, mental=6),
    ),
    "ウルトラリラックス": Practice(
        names=["ウルトラリラックス"],
        flag=PracticeFlag.STRETCH.value
        | PracticeFlag.AROMATHERAPY.value
        | PracticeFlag.HOT_SPRING.value,
        status=PracticeStatus(stamina=6, technique=2, physical=10, mental=8),
    ),
    "空中戦のスペシャリスト": Practice(
        names=["空中戦のスペシャリスト"],
        flag=PracticeFlag.SET_PIECE.value
        | PracticeFlag.HEADING.value
        | PracticeFlag.KICK.value,
        status=PracticeStatus(kick=2, technique=2, physical=6, jump=16),
    ),
    "最後の切り札": Practice(
        names=["最後の切り札"],
        flag=PracticeFlag.SET_PIECE.value
        | PracticeFlag.PASS.value
        | PracticeFlag.HOT_SPRING.value,
        status=PracticeStatus(kick=8, speed=8, physical=6, jump=4),
    ),
    "サイドアタック": Practice(
        names=["サイドアタック"],
        flag=PracticeFlag.DRIBBLE.value | PracticeFlag.RUNNING.value,
        status=PracticeStatus(speed=10, stamina=10, physical=2, mental=4),
    ),
    "卓越キープ力": Practice(
        names=["卓越キープ力"],
        flag=PracticeFlag.LIFTING.value
        | PracticeFlag.RUNNING.value
        | PracticeFlag.ZEN_MEDITATION.value,
        status=PracticeStatus(speed=6, stamina=6, technique=8, mental=6),
    ),
    "中盤のマエストロ": Practice(
        names=["中盤のマエストロ"],
        flag=PracticeFlag.PLACE_KICK.value
        | PracticeFlag.PASS.value
        | PracticeFlag.AGILITY.value,
        status=PracticeStatus(kick=5, speed=8, technique=5, mental=8),
    ),
    "ロングスロー": Practice(
        names=["ロングスロー"],
        flag=PracticeFlag.WEIGHT.value
        | PracticeFlag.AEROBICS.value
        | PracticeFlag.HOT_SPRING.value,
        status=PracticeStatus(stamina=6, technique=4, physical=12, mental=4),
    ),
    "アグレッシブボランチ": Practice(
        names=["アグレッシブボランチ"],
        flag=PracticeFlag.PRESS.value
        | PracticeFlag.DRIBBLE.value
        | PracticeFlag.SLIDING.value,
        status=PracticeStatus(kick=3, speed=6, stamina=6, technique=4, physical=6),
    ),
    "鬼プレス": Practice(
        names=["鬼プレス"],
        flag=PracticeFlag.PRESS.value
        | PracticeFlag.WEIGHT.value
        | PracticeFlag.MINI_CAMP.value,
        status=PracticeStatus(speed=6, stamina=8, technique=2, mental=8),
    ),
    "ホーミングクロス": Practice(
        names=["ホーミングクロス"],
        flag=PracticeFlag.PLACE_KICK.value
        | PracticeFlag.KICK.value
        | PracticeFlag.MINI_CAMP.value,
        status=PracticeStatus(
            kick=6, speed=4, stamina=4, technique=2, physical=4, mental=4
        ),
    ),
    "ロスタイムの奇跡": Practice(
        names=["ロスタイムの奇跡"],
        flag=PracticeFlag.COUNTER.value
        | PracticeFlag.SET_PIECE.value
        | PracticeFlag.AIKIDO.value,
        status=PracticeStatus(kick=2, speed=4, technique=2, mental=16),
    ),
    "スライディングヘッド": Practice(
        names=["スライディングヘッド"],
        flag=PracticeFlag.HEADING.value
        | PracticeFlag.SLIDING.value
        | PracticeFlag.HOT_SPRING.value,
        status=PracticeStatus(kick=3, technique=2, physical=6, jump=6, mental=6),
    ),
    "鉄拳制裁": Practice(
        names=["鉄拳制裁"],
        flag=PracticeFlag.MAN_TO_MAN.value
        | PracticeFlag.WEIGHT.value
        | PracticeFlag.AIKIDO.value,
        status=PracticeStatus(kick=5, physical=12, mental=6),
    ),
    "鋼のボディ": Practice(
        names=["鋼のボディ"],
        flag=PracticeFlag.VIDEO_ANALYSIS.value
        | PracticeFlag.WEIGHT.value
        | PracticeFlag.KICK.value,
        status=PracticeStatus(kick=4, technique=3, physical=16),
    ),
    "ヘディングシュート": Practice(
        names=["ヘディングシュート"],
        flag=PracticeFlag.HEADING.value | PracticeFlag.AGILITY.value,
        status=PracticeStatus(kick=3, physical=6, jump=14),
    ),
    "鬼神のセーブ": Practice(
        names=["鬼神のセーブ"],
        flag=PracticeFlag.AEROBICS.value
        | PracticeFlag.ZEN_MEDITATION.value
        | PracticeFlag.PK_PRACTICE.value,
        status=PracticeStatus(stamina=4, technique=8, mental=10),
    ),
    "究極リフレッシュ": Practice(
        names=["究極リフレッシュ"],
        flag=PracticeFlag.AEROBICS.value
        | PracticeFlag.AROMATHERAPY.value
        | PracticeFlag.KARAOKE.value,
        status=PracticeStatus(stamina=12, technique=2, mental=8),
    ),
    "シュートコースカット": Practice(
        names=["シュートコースカット"],
        flag=PracticeFlag.SLIDING.value | PracticeFlag.STRETCH.value,
        status=PracticeStatus(speed=6, technique=2, physical=8, mental=6),
    ),
    "すっぽんマーク": Practice(
        names=["すっぽんマーク"],
        flag=PracticeFlag.MAN_TO_MAN.value | PracticeFlag.RUNNING.value,
        status=PracticeStatus(speed=4, stamina=10, physical=4, mental=4),
    ),
    "ターゲットマン": Practice(
        names=["ターゲットマン"],
        flag=PracticeFlag.COUNTER.value
        | PracticeFlag.HEADING.value
        | PracticeFlag.WEIGHT.value,
        status=PracticeStatus(kick=5, speed=5, stamina=5, technique=2, jump=5),
    ),
    "大激怒": Practice(
        names=["大激怒"],
        flag=PracticeFlag.MAN_TO_MAN.value
        | PracticeFlag.KICK.value
        | PracticeFlag.AGILITY.value,
        status=PracticeStatus(kick=2, technique=6, physical=8, jump=6),
    ),
    "魂のラストパス": Practice(
        names=["魂のラストパス"],
        flag=PracticeFlag.COUNTER.value
        | PracticeFlag.PASS.value
        | PracticeFlag.ZEN_MEDITATION.value,
        status=PracticeStatus(speed=6, stamina=4, technique=4, mental=8),
    ),
    "ベルベットパス": Practice(
        names=["ベルベットパス"],
        flag=PracticeFlag.PASS.value | PracticeFlag.STRETCH.value,
        status=PracticeStatus(speed=10, technique=4, physical=4, mental=4),
    ),
    "マグネットトラップ": Practice(
        names=["マグネットトラップ"],
        flag=PracticeFlag.LIFTING.value
        | PracticeFlag.STRETCH.value
        | PracticeFlag.IMAGE_TRAINING.value,
        status=PracticeStatus(speed=6, technique=8, physical=4, mental=4),
    ),
    "友情のホットライン": Practice(
        names=["友情のホットライン"],
        flag=PracticeFlag.PASS.value
        | PracticeFlag.AEROBICS.value
        | PracticeFlag.MINI_CAMP.value,
        status=PracticeStatus(speed=6, stamina=8, technique=4, physical=2, mental=2),
    ),
    "アクロバット": Practice(
        names=["アクロバット"],
        flag=PracticeFlag.COUNTER.value
        | PracticeFlag.AEROBICS.value
        | PracticeFlag.STRETCH.value,
        status=PracticeStatus(speed=6, stamina=5, technique=2, physical=6, jump=2),
    ),
    "ダイアゴナルラン": Practice(
        names=["ダイアゴナルラン"],
        flag=PracticeFlag.RUNNING.value | PracticeFlag.IMAGE_TRAINING.value,
        status=PracticeStatus(speed=6, stamina=8, technique=1, mental=6),
    ),
    "伝説のフリーキック": Practice(
        names=["伝説のフリーキック"],
        flag=PracticeFlag.PLACE_KICK.value
        | PracticeFlag.MINI_CAMP.value
        | PracticeFlag.IMAGE_TRAINING.value,
        status=PracticeStatus(kick=11, mental=10),
    ),
    "トータルフットボール": Practice(
        names=["トータルフットボール"],
        flag=PracticeFlag.LINE_CONTROL.value
        | PracticeFlag.DRIBBLE.value
        | PracticeFlag.MINI_CAMP.value,
        status=PracticeStatus(
            kick=3, speed=3, stamina=3, technique=3, physical=3, jump=3, mental=3
        ),
    ),
    "稲妻ドリブル": Practice(
        names=["稲妻ドリブル"],
        flag=PracticeFlag.MINI_GAME.value
        | PracticeFlag.DRIBBLE.value
        | PracticeFlag.KICK.value,
        status=PracticeStatus(kick=2, speed=6, technique=6, physical=6),
    ),
    "イリュージョンステップ": Practice(
        names=["イリュージョンステップ"],
        flag=PracticeFlag.DASH.value
        | PracticeFlag.AGILITY.value
        | PracticeFlag.AROMATHERAPY.value,
        status=PracticeStatus(speed=10, technique=6, mental=4),
    ),
    "掟破りの攻撃参加": Practice(
        names=["掟破りの攻撃参加"],
        flag=PracticeFlag.SET_PIECE.value
        | PracticeFlag.RUNNING.value
        | PracticeFlag.KARAOKE.value,
        status=PracticeStatus(kick=12, stamina=8),
    ),
    "カテナチオ": Practice(
        names=["カテナチオ"],
        flag=PracticeFlag.VIDEO_ANALYSIS.value
        | PracticeFlag.MAN_TO_MAN.value
        | PracticeFlag.LINE_CONTROL.value,
        status=PracticeStatus(kick=2, speed=4, stamina=6, technique=2, physical=6),
    ),
    "キャプテンシー": Practice(
        names=["キャプテンシー"],
        flag=PracticeFlag.RUNNING.value | PracticeFlag.MEETING.value,
        status=PracticeStatus(stamina=10, mental=10),
    ),
    "キラーパス": Practice(
        names=["キラーパス"],
        flag=PracticeFlag.PASS.value
        | PracticeFlag.KICK.value
        | PracticeFlag.AROMATHERAPY.value,
        status=PracticeStatus(kick=2, speed=5, technique=5, physical=5, mental=3),
    ),
    "決起集会": Practice(
        names=["決起集会"],
        flag=PracticeFlag.MAN_TO_MAN.value
        | PracticeFlag.MEETING.value
        | PracticeFlag.KARAOKE.value,
        status=PracticeStatus(speed=4, stamina=4, jump=4, mental=8),
    ),
    "高速ドリブル": Practice(
        names=["高速ドリブル"],
        flag=PracticeFlag.DRIBBLE.value | PracticeFlag.DASH.value,
        status=PracticeStatus(speed=12, stamina=4, technique=4),
    ),
    "スーパーセーブ": Practice(
        names=["スーパーセーブ"],
        flag=PracticeFlag.HEADING.value | PracticeFlag.ZEN_MEDITATION.value,
        status=PracticeStatus(stamina=4, jump=8, mental=8),
    ),
    "チーム愛": Practice(
        names=["チーム愛"],
        flag=PracticeFlag.AUTOGRAPH_SESSION.value
        | PracticeFlag.AROMATHERAPY.value
        | PracticeFlag.MEETING.value,
        status=PracticeStatus(mental=20),
    ),
    "チェイシング": Practice(
        names=["チェイシング"],
        flag=PracticeFlag.PRESS.value | PracticeFlag.AEROBICS.value,
        status=PracticeStatus(speed=6, stamina=8, physical=6),
    ),
    "熱血コーチング": Practice(
        names=["熱血コーチング"],
        flag=PracticeFlag.MINI_GAME.value
        | PracticeFlag.LINE_CONTROL.value
        | PracticeFlag.AIKIDO.value,
        status=PracticeStatus(stamina=6, technique=4, mental=10),
    ),
    "ノールックパス": Practice(
        names=["ノールックパス"],
        flag=PracticeFlag.PASS.value
        | PracticeFlag.DASH.value
        | PracticeFlag.IMAGE_TRAINING.value,
        status=PracticeStatus(speed=6, technique=6, mental=8),
    ),
    "バイシクルシュート": Practice(
        names=["バイシクルシュート"],
        flag=PracticeFlag.SHOOT.value
        | PracticeFlag.AEROBICS.value
        | PracticeFlag.AIKIDO.value,
        status=PracticeStatus(kick=4, stamina=6, technique=4, physical=6),
    ),
    "必殺スライディング": Practice(
        names=["必殺スライディング"],
        flag=PracticeFlag.SLIDING.value
        | PracticeFlag.KICK.value
        | PracticeFlag.AIKIDO.value,
        status=PracticeStatus(kick=3, technique=7, physical=10),
    ),
    "ファンタジスタ": Practice(
        names=["ファンタジスタ"],
        flag=PracticeFlag.PLACE_KICK.value
        | PracticeFlag.AEROBICS.value
        | PracticeFlag.AUTOGRAPH_SESSION.value,
        status=PracticeStatus(kick=10, technique=4, physical=6),
    ),
    "FKマイスター": Practice(
        names=["FKマイスター"],
        flag=PracticeFlag.SET_PIECE.value
        | PracticeFlag.PLACE_KICK.value
        | PracticeFlag.PK_PRACTICE.value,
        status=PracticeStatus(kick=12, mental=8),
    ),
    "シャンパンサッカー": Practice(
        names=["シャンパンサッカー"],
        flag=PracticeFlag.MINI_GAME.value
        | PracticeFlag.PASS.value
        | PracticeFlag.AGILITY.value,
        status=PracticeStatus(kick=3, speed=10, technique=6),
    ),
    "ドライブシュート": Practice(
        names=["ドライブシュート"],
        flag=PracticeFlag.COUNTER.value
        | PracticeFlag.SHOOT.value
        | PracticeFlag.DASH.value,
        status=PracticeStatus(kick=9, speed=10),
    ),
    "ハイハイトレイン": Practice(
        names=["ハイハイトレイン"],
        flag=PracticeFlag.LINE_CONTROL.value
        | PracticeFlag.STRETCH.value
        | PracticeFlag.HOT_SPRING.value,
        status=PracticeStatus(speed=4, stamina=2, physical=7, jump=2, mental=4),
    ),
    "オーバーラップ": Practice(
        names=["オーバーラップ"],
        flag=PracticeFlag.COUNTER.value | PracticeFlag.RUNNING.value,
        status=PracticeStatus(speed=6, stamina=12),
    ),
    "カバーリング": Practice(
        names=["カバーリング"],
        flag=PracticeFlag.LINE_CONTROL.value | PracticeFlag.DASH.value,
        status=PracticeStatus(kick=2, speed=6, stamina=4, jump=6),
    ),
    "強烈ミドル": Practice(
        names=["強烈ミドル"],
        flag=PracticeFlag.SHOOT.value
        | PracticeFlag.WEIGHT.value
        | PracticeFlag.AUTOGRAPH_SESSION.value,
        status=PracticeStatus(kick=14, physical=4),
    ),
    "蹴球プロフェッサー": Practice(
        names=["蹴球プロフェッサー"],
        flag=PracticeFlag.VIDEO_ANALYSIS.value
        | PracticeFlag.SET_PIECE.value
        | PracticeFlag.CALCIOBIT.value,
        status=PracticeStatus(kick=4, speed=4, technique=2, mental=8),
    ),
    "数的優位": Practice(
        names=["数的優位"],
        flag=PracticeFlag.LINE_CONTROL.value | PracticeFlag.AGILITY.value,
        status=PracticeStatus(speed=5, stamina=5, jump=4, mental=4),
    ),
    "仁王立ち": Practice(
        names=["仁王立ち"],
        flag=PracticeFlag.KICK.value | PracticeFlag.ZEN_MEDITATION.value,
        status=PracticeStatus(technique=4, physical=10, mental=4),
    ),
    "ロケットシュート": Practice(
        names=["ロケットシュート"],
        flag=PracticeFlag.SHOOT.value | PracticeFlag.RUNNING.value,
        status=PracticeStatus(kick=5, speed=6, stamina=6, technique=1),
    ),
    "ロングフィード": Practice(
        names=["ロングフィード"],
        flag=PracticeFlag.PLACE_KICK.value | PracticeFlag.WEIGHT.value,
        status=PracticeStatus(kick=8, physical=6, mental=4),
    ),
    "オーバートレーニング": Practice(
        names=["オーバートレーニング"],
        flag=PracticeFlag.SLIDING.value
        | PracticeFlag.RUNNING.value
        | PracticeFlag.WEIGHT.value,
        status=PracticeStatus(kick=-1, stamina=-4, physical=24, mental=-2),
    ),
    "決死のブロック": Practice(
        names=["決死のブロック"],
        flag=PracticeFlag.SLIDING.value | PracticeFlag.ZEN_MEDITATION.value,
        status=PracticeStatus(technique=3, physical=6, mental=8),
    ),
    "ゴールの嗅覚": Practice(
        names=["ゴールの嗅覚"],
        flag=PracticeFlag.ZEN_MEDITATION.value
        | PracticeFlag.AROMATHERAPY.value
        | PracticeFlag.IMAGE_TRAINING.value,
        status=PracticeStatus(kick=3, speed=4, technique=3, jump=3, mental=4),
    ),
    "スーパーサブ": Practice(
        names=["スーパーサブ"],
        flag=PracticeFlag.DASH.value | PracticeFlag.PK_PRACTICE.value,
        status=PracticeStatus(kick=3, speed=8, jump=6),
    ),
    "超ロングシュート": Practice(
        names=["超ロングシュート"],
        flag=PracticeFlag.SHOOT.value
        | PracticeFlag.KICK.value
        | PracticeFlag.CALCIOBIT.value,
        status=PracticeStatus(kick=8, technique=1, physical=4, mental=4),
    ),
    "闘将": Practice(
        names=["闘将"],
        flag=PracticeFlag.DASH.value | PracticeFlag.AIKIDO.value,
        status=PracticeStatus(kick=2, speed=4, technique=3, physical=4, mental=4),
    ),
    "ピッチの監督": Practice(
        names=["ピッチの監督"],
        flag=PracticeFlag.VIDEO_ANALYSIS.value
        | PracticeFlag.PK_PRACTICE.value
        | PracticeFlag.MEETING.value,
        status=PracticeStatus(kick=5, technique=2, mental=10),
    ),
    "ミラクルループ": Practice(
        names=["ミラクルループ"],
        flag=PracticeFlag.MINI_GAME.value
        | PracticeFlag.SHOOT.value
        | PracticeFlag.ZEN_MEDITATION.value,
        status=PracticeStatus(kick=7, technique=2, mental=8),
    ),
    "カミソリドリブル": Practice(
        names=["カミソリドリブル"],
        flag=PracticeFlag.DRIBBLE.value | PracticeFlag.IMAGE_TRAINING.value,
        status=PracticeStatus(speed=6, technique=6, mental=4),
    ),
    "ゴールの守護神": Practice(
        names=["ゴールの守護神"],
        flag=PracticeFlag.SET_PIECE.value | PracticeFlag.AGILITY.value,
        status=PracticeStatus(technique=2, jump=10, mental=4),
    ),
    "サイドチェンジ": Practice(
        names=["サイドチェンジ"],
        flag=PracticeFlag.VIDEO_ANALYSIS.value | PracticeFlag.PLACE_KICK.value,
        status=PracticeStatus(kick=4, stamina=6, mental=6),
    ),
    "サンバステップ": Practice(
        names=["サンバステップ"],
        flag=PracticeFlag.VIDEO_ANALYSIS.value
        | PracticeFlag.SLIDING.value
        | PracticeFlag.AGILITY.value,
        status=PracticeStatus(
            kick=2, speed=3, technique=3, physical=3, jump=4, mental=1
        ),
    ),
    "シミュレーション": Practice(
        names=["シミュレーション"],
        flag=PracticeFlag.SHOOT.value
        | PracticeFlag.AGILITY.value
        | PracticeFlag.IMAGE_TRAINING.value,
        status=PracticeStatus(speed=24, stamina=-4, mental=-4),
    ),
    "シャドーストライカー": Practice(
        names=["シャドーストライカー"],
        flag=PracticeFlag.VIDEO_ANALYSIS.value
        | PracticeFlag.SHOOT.value
        | PracticeFlag.HOT_SPRING.value,
        status=PracticeStatus(kick=7, speed=5, technique=2, mental=2),
    ),
    "スティールハート": Practice(
        names=["スティールハート"],
        flag=PracticeFlag.PK_PRACTICE.value | PracticeFlag.AIKIDO.value,
        status=PracticeStatus(kick=3, technique=1, mental=12),
    ),
    "波状攻撃": Practice(
        names=["波状攻撃"],
        flag=PracticeFlag.MINI_GAME.value | PracticeFlag.RUNNING.value,
        status=PracticeStatus(kick=2, speed=4, stamina=4, technique=2, mental=4),
    ),
    "ピンポイントパス": Practice(
        names=["ピンポイントパス"],
        flag=PracticeFlag.PASS.value | PracticeFlag.AIKIDO.value,
        status=PracticeStatus(speed=6, technique=4, mental=6),
    ),
    "遅延行為": Practice(
        names=["遅延行為"],
        flag=PracticeFlag.PLACE_KICK.value
        | PracticeFlag.RUNNING.value
        | PracticeFlag.HOT_SPRING.value,
        status=PracticeStatus(speed=-4, stamina=24, jump=-2, mental=-2),
    ),
    "ラッキーボーイ": Practice(
        names=["ラッキーボーイ"],
        flag=PracticeFlag.COUNTER.value
        | PracticeFlag.AUTOGRAPH_SESSION.value
        | PracticeFlag.PK_PRACTICE.value,
        status=PracticeStatus(kick=5, speed=10, technique=1),
    ),
    "黄金の足": Practice(
        names=["黄金の足"],
        flag=PracticeFlag.PRESS.value
        | PracticeFlag.KICK.value
        | PracticeFlag.MEETING.value,
        status=PracticeStatus(
            kick=2, speed=2, stamina=1, technique=2, physical=4, mental=4
        ),
    ),
    "ゲームメーカー": Practice(
        names=["ゲームメーカー"],
        flag=PracticeFlag.PASS.value | PracticeFlag.CALCIOBIT.value,
        status=PracticeStatus(speed=6, technique=3, mental=6),
    ),
    "ドリブルシュート": Practice(
        names=["ドリブルシュート"],
        flag=PracticeFlag.SHOOT.value | PracticeFlag.DRIBBLE.value,
        status=PracticeStatus(kick=6, speed=6, technique=3),
    ),
    "ナックルシュート": Practice(
        names=["ナックルシュート"],
        flag=PracticeFlag.SHOOT.value
        | PracticeFlag.AROMATHERAPY.value
        | PracticeFlag.MINI_CAMP.value,
        status=PracticeStatus(kick=6, technique=3, mental=6),
    ),
    "バナナシュート": Practice(
        names=["バナナシュート"],
        flag=PracticeFlag.SHOOT.value | PracticeFlag.PLACE_KICK.value,
        status=PracticeStatus(kick=11, mental=4),
    ),
    "ハングリー精神": Practice(
        names=["ハングリー精神"],
        flag=PracticeFlag.WEIGHT.value | PracticeFlag.ZEN_MEDITATION.value,
        status=PracticeStatus(kick=2, stamina=6, technique=3, physical=4),
    ),
    "ボールのマジシャン": Practice(
        names=["ボールのマジシャン"],
        flag=PracticeFlag.PLACE_KICK.value
        | PracticeFlag.LIFTING.value
        | PracticeFlag.HEADING.value,
        status=PracticeStatus(kick=7, technique=8),
    ),
    "ムードメーカー": Practice(
        names=["ムードメーカー"],
        flag=PracticeFlag.VIDEO_ANALYSIS.value
        | PracticeFlag.MINI_GAME.value
        | PracticeFlag.KARAOKE.value,
        status=PracticeStatus(kick=2, stamina=4, technique=3, mental=6),
    ),
    "インターセプト": Practice(
        names=["インターセプト"],
        flag=PracticeFlag.SLIDING.value | PracticeFlag.IMAGE_TRAINING.value,
        status=PracticeStatus(technique=4, physical=6, mental=4),
    ),
    "攻撃の要": Practice(
        names=["攻撃の要"],
        flag=PracticeFlag.DRIBBLE.value | PracticeFlag.PK_PRACTICE.value,
        status=PracticeStatus(kick=4, speed=6, stamina=2, technique=2),
    ),
    "司令塔": Practice(
        names=["司令塔"],
        flag=PracticeFlag.MINI_GAME.value | PracticeFlag.MINI_CAMP.value,
        status=PracticeStatus(kick=2, stamina=4, technique=2, mental=6),
    ),
    "スペースのケア": Practice(
        names=["スペースのケア"],
        flag=PracticeFlag.MINI_GAME.value | PracticeFlag.AEROBICS.value,
        status=PracticeStatus(stamina=6, technique=4, physical=4),
    ),
    "二次攻撃": Practice(
        names=["二次攻撃"],
        flag=PracticeFlag.PRESS.value | PracticeFlag.DASH.value,
        status=PracticeStatus(kick=4, speed=4, technique=2, jump=4),
    ),
    "ファンサービス": Practice(
        names=["ファンサービス"],
        flag=PracticeFlag.VIDEO_ANALYSIS.value | PracticeFlag.AUTOGRAPH_SESSION.value,
        status=PracticeStatus(stamina=4, mental=10),
    ),
    "ブラインドプレーン": Practice(
        names=["ブラインドプレーン"],
        flag=PracticeFlag.SET_PIECE.value
        | PracticeFlag.LIFTING.value
        | PracticeFlag.WEIGHT.value,
        status=PracticeStatus(kick=3, technique=5, physical=4, mental=2),
    ),
    "ポストプレー": Practice(
        names=["ポストプレー"],
        flag=PracticeFlag.HEADING.value | PracticeFlag.PASS.value,
        status=PracticeStatus(technique=6, physical=8),
    ),
    "ボディバランス": Practice(
        names=["ボディバランス"],
        flag=PracticeFlag.LIFTING.value | PracticeFlag.KICK.value,
        status=PracticeStatus(technique=7, physical=7),
    ),
    "マリーシア": Practice(
        names=["マリーシア"],
        flag=PracticeFlag.SET_PIECE.value | PracticeFlag.AUTOGRAPH_SESSION.value,
        status=PracticeStatus(kick=2, speed=8, stamina=-2, mental=6),
    ),
    "ユーティリティ": Practice(
        names=["ユーティリティ"],
        flag=PracticeFlag.VIDEO_ANALYSIS.value | PracticeFlag.STRETCH.value,
        status=PracticeStatus(kick=2, speed=4, physical=4, mental=4),
    ),
    "オフサイドトラップ": Practice(
        names=["オフサイドトラップ"],
        flag=PracticeFlag.LINE_CONTROL.value | PracticeFlag.MEETING.value,
        status=PracticeStatus(stamina=4, technique=1, mental=8),
    ),
    "声の連携": Practice(
        names=["声の連携"],
        flag=PracticeFlag.LINE_CONTROL.value | PracticeFlag.KARAOKE.value,
        status=PracticeStatus(stamina=4, technique=1, mental=8),
    ),
    "シザーズフェイント": Practice(
        names=["シザーズフェイント"],
        flag=PracticeFlag.AGILITY.value | PracticeFlag.AUTOGRAPH_SESSION.value,
        status=PracticeStatus(speed=4, technique=3, mental=6),
    ),
    "ダイレクトパス": Practice(
        names=["ダイレクトパス"],
        flag=PracticeFlag.LIFTING.value | PracticeFlag.PASS.value,
        status=PracticeStatus(speed=7, technique=6),
    ),
    "不屈の闘志": Practice(
        names=["不屈の闘志"],
        flag=PracticeFlag.PRESS.value | PracticeFlag.ZEN_MEDITATION.value,
        status=PracticeStatus(technique=3, mental=10),
    ),
    "ワンダーボーイ": Practice(
        names=["ワンダーボーイ"],
        flag=PracticeFlag.COUNTER.value
        | PracticeFlag.AROMATHERAPY.value
        | PracticeFlag.CALCIOBIT.value,
        status=PracticeStatus(kick=3, speed=6, technique=4),
    ),
    "拠点のくさび": Practice(
        names=["拠点のくさび"],
        flag=PracticeFlag.MAN_TO_MAN.value | PracticeFlag.COUNTER.value,
        status=PracticeStatus(speed=2, stamina=4, technique=2, physical=4),
    ),
    "クライフターン": Practice(
        names=["クライフターン"],
        flag=PracticeFlag.AGILITY.value | PracticeFlag.AEROBICS.value,
        status=PracticeStatus(speed=6, technique=6),
    ),
    "コンパクトフィールド": Practice(
        names=["コンパクトフィールド"],
        flag=PracticeFlag.LINE_CONTROL.value | PracticeFlag.PRESS.value,
        status=PracticeStatus(speed=4, stamina=4, mental=4),
    ),
    "鉄壁ディフェンス": Practice(
        names=["鉄壁ディフェンス"],
        flag=PracticeFlag.PRESS.value | PracticeFlag.MAN_TO_MAN.value,
        status=PracticeStatus(stamina=5, technique=2, physical=5),
    ),
    "反転速攻": Practice(
        names=["反転速攻"],
        flag=PracticeFlag.COUNTER.value | PracticeFlag.SLIDING.value,
        status=PracticeStatus(speed=6, technique=3, physical=3),
    ),
    "マークの受け渡し": Practice(
        names=["マークの受け渡し"],
        flag=PracticeFlag.MAN_TO_MAN.value | PracticeFlag.CALCIOBIT.value,
        status=PracticeStatus(stamina=4, technique=2, physical=2, mental=4),
    ),
    "アイコンタクト": Practice(
        names=["アイコンタクト"],
        flag=PracticeFlag.MINI_GAME.value | PracticeFlag.MEETING.value,
        status=PracticeStatus(kick=1, speed=2, stamina=2, technique=2, mental=4),
    ),
    "オプションプレー": Practice(
        names=["オプションプレー"],
        flag=PracticeFlag.SET_PIECE.value | PracticeFlag.IMAGE_TRAINING.value,
        status=PracticeStatus(kick=3, technique=2, jump=4, mental=2),
    ),
    "ボレーシュート": Practice(
        names=["ボレーシュート"],
        flag=PracticeFlag.SHOOT.value | PracticeFlag.STRETCH.value,
        status=PracticeStatus(kick=9, technique=2),
    ),
    "ワイドスペース": Practice(
        names=["ワイドスペース"],
        flag=PracticeFlag.MINI_GAME.value | PracticeFlag.COUNTER.value,
        status=PracticeStatus(kick=2, speed=4, stamina=4, technique=1),
    ),
    "ワンサイドカット": Practice(
        names=["ワンサイドカット"],
        flag=PracticeFlag.PRESS.value | PracticeFlag.IMAGE_TRAINING.value,
        status=PracticeStatus(speed=3, technique=3, mental=5),
    ),
    "ワントラップシュート": Practice(
        names=["ワントラップシュート"],
        flag=PracticeFlag.LIFTING.value | PracticeFlag.SHOOT.value,
        status=PracticeStatus(kick=6, technique=5),
    ),
    "トライアングル": Practice(
        names=["トライアングル"],
        flag=PracticeFlag.VIDEO_ANALYSIS.value | PracticeFlag.PASS.value,
        status=PracticeStatus(kick=1, speed=6, technique=3),
    ),
    "トリッキーフェイント": Practice(
        names=["トリッキーフェイント"],
        flag=PracticeFlag.VIDEO_ANALYSIS.value | PracticeFlag.LIFTING.value,
        status=PracticeStatus(kick=2, speed=4, technique=4),
    ),
    "トリックプレイ": Practice(
        names=["トリックプレイ"],
        flag=PracticeFlag.SET_PIECE.value | PracticeFlag.MEETING.value,
        status=PracticeStatus(kick=2, mental=8),
    ),
    "マジックトラップ": Practice(
        names=["マジックトラップ"],
        flag=PracticeFlag.LIFTING.value | PracticeFlag.AIKIDO.value,
        status=PracticeStatus(technique=6, mental=4),
    ),
    "ゆりかごダンス": Practice(
        names=["ゆりかごダンス"],
        flag=PracticeFlag.MAN_TO_MAN.value
        | PracticeFlag.MINI_GAME.value
        | PracticeFlag.AROMATHERAPY.value,
        status=PracticeStatus(
            kick=1, stamina=2, technique=1, physical=2, jump=2, mental=2
        ),
    ),
    "アフターチャージ": Practice(
        names=["アフターチャージ"],
        flag=PracticeFlag.PRESS.value
        | PracticeFlag.KICK.value
        | PracticeFlag.KARAOKE.value,
        status=PracticeStatus(kick=12, technique=-2, mental=-2),
    ),
    "ブラインドシュート": Practice(
        names=["ブラインドシュート"],
        flag=PracticeFlag.MAN_TO_MAN.value | PracticeFlag.SHOOT.value,
        status=PracticeStatus(kick=5, technique=3),
    ),
    "神の手": Practice(
        names=["神の手"],
        flag=PracticeFlag.PRESS.value
        | PracticeFlag.SHOOT.value
        | PracticeFlag.HEADING.value,
        status=PracticeStatus(kick=12, technique=-2, mental=-4),
    ),
    "キーパーチャージ": Practice(
        names=["キーパーチャージ"],
        flag=PracticeFlag.LINE_CONTROL.value
        | PracticeFlag.SHOOT.value
        | PracticeFlag.SLIDING.value,
        status=PracticeStatus(kick=-2, technique=8, jump=-2, mental=-2),
    ),
    "現実逃避": Practice(
        names=["現実逃避"],
        flag=PracticeFlag.KARAOKE.value
        | PracticeFlag.CALCIOBIT.value
        | PracticeFlag.HOT_SPRING.value,
        status=PracticeStatus(technique=8, physical=-4, mental=-2),
    ),
}
