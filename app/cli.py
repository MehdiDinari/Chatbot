import argparse, json, sys
from .ingest import ingest
from .qa import answer_question
from .config import settings

def main():
    p = argparse.ArgumentParser(description="BookBot FR/EN (local by default)")
    sub = p.add_subparsers(dest="cmd", required=True)

    pi = sub.add_parser("ingest")
    pi.add_argument("--paths", nargs="+", required=True)
    pi.add_argument("--index", default=settings.index_path)
    pi.add_argument("--store", default=settings.store_path)
    pi.add_argument("--max_chunk_chars", type=int, default=settings.max_chunk_chars)
    pi.add_argument("--chunk_overlap", type=int, default=settings.chunk_overlap)

    pq = sub.add_parser("ask")
    pq.add_argument("question", nargs="+")
    pq.add_argument("--index", default=settings.index_path)
    pq.add_argument("--store", default=settings.store_path)
    pq.add_argument("--k", type=int, default=6)
    pq.add_argument("--no_rerank", action="store_true")
    pq.add_argument("--provider", choices=["openai", "local"], default="local")

    args = p.parse_args()
    if args.cmd == "ingest":
        res = ingest(args.paths, args.index, args.store, args.max_chunk_chars, args.chunk_overlap)
        print(json.dumps(res, ensure_ascii=False, indent=2))
    elif args.cmd == "ask":
        q = " ".join(args.question)
        res = answer_question(args.store, args.index, q, k=args.k, use_rerank=(not args.no_rerank), provider=args.provider)
        print(json.dumps(res, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
