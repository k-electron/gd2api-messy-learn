Sources of four phrase files, in a compact notation that the scripts expand:

    python tools/bank/build_advice.py data/source/bank/advice.jsonl      # from advice/*.txt
    python tools/bank/build_delivery.py data/source/bank/delivery.jsonl  # from delivery/*.txt
    python tools/bank/side/build_side.py                                 # side.jsonl and answers.jsonl from side/*.txt

Change the text files, not the expanded ones. The other files in `data/source/bank/` are written by hand.

Three more sources of `advice.jsonl`: `advice_ends.txt` holds the closing sentence of an answer per question and fact (the first `[pattern]` that fits the
quoted fact wins; the last section that names a question wins), and `advice_not.txt` holds facts that must not be quoted for a question. `advice_fit.txt` names the products
(accessories, refills, cases) that a question must not be asked about.
`rare.txt` lists striking sentences; both builders mark lines that contain one as `rare`, and the loader draws them seldom.
