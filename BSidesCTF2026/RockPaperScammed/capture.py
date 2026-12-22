# python3 capture.py --base http://TARGET --out isRandom_log.txt
import argparse
import json
import sys
import time

import requests

MOVE = "rock"
PLAYS_PER_ROUND = 10
ROUNDS = 10


def restart(session, base):
    r = session.post(f"{base}/api/restart", timeout=10)
    r.raise_for_status()
    return r.json()


def play(session, base, move=MOVE):
    r = session.post(f"{base}/api/play", json={"move": move}, timeout=10)
    r.raise_for_status()
    return r.json()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True, help="Base URL của instance")
    ap.add_argument("--out", default="isRandom_log.txt")
    ap.add_argument("--delay", type=float, default=0.3,
                     help="Giãn cách giữa các request (giây), tránh spam liên tục")
    args = ap.parse_args()

    session = requests.Session()

    with open(args.out, "w", encoding="utf-8") as log:
        log.write(f"# RPS log — {ROUNDS} vòng x {PLAYS_PER_ROUND} lần chơi "
                   f"(luôn ra '{MOVE}')\n")
        log.write(f"# base = {args.base}\n")
        log.write(f"# bắt đầu lúc {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")

        for round_i in range(1, ROUNDS + 1):
            state = restart(session, args.base)
            ts = time.strftime("%Y-%m-%d %H:%M:%S")
            print(f"[vòng {round_i}] restart -> {json.dumps(state, ensure_ascii=False)}")
            log.write(f"=== VÒNG {round_i} === (restart lúc {ts})\n")
            log.write(f"restart_response: {json.dumps(state, ensure_ascii=False)}\n")

            for play_i in range(1, PLAYS_PER_ROUND + 1):
                try:
                    data = play(session, args.base, MOVE)
                except requests.RequestException as e:
                    print(f"  [!] lỗi request: {e}")
                    log.write(f"  play {play_i}: ERROR {e}\n")
                    time.sleep(args.delay)
                    continue

                line = (
                    f"  play {play_i}: you={data.get('you')} "
                    f"house={data.get('house')} result={data.get('result')} "
                    f"round={data.get('round')} streak={data.get('streak')} "
                    f"best={data.get('best')}"
                )
                print(line)
                log.write(line + "\n")
                log.write(f"    raw: {json.dumps(data, ensure_ascii=False)}\n")

                time.sleep(args.delay)

            log.write("\n")
            log.flush()

        log.write(f"# kết thúc lúc {time.strftime('%Y-%m-%d %H:%M:%S')}\n")

    print(f"\n[*] Đã ghi log đầy đủ vào {args.out}")


if __name__ == "__main__":
    sys.exit(main())
