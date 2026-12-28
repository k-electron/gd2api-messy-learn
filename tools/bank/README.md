Sources of four phrase files, in a compact notation that the scripts expand:

    python tools/bank/build_advice.py data/source/bank/advice.jsonl      # from advice/*.txt
    python tools/bank/build_delivery.py data/source/bank/delivery.jsonl  # from delivery/*.txt
    python tools/bank/side/build_side.py                                 # side.jsonl and answers.jsonl from side/*.txt

Change the text files, not the expanded ones. The other files in `data/source/bank/` are written by hand.
