Sources of two phrase files, in a compact notation that the scripts expand:

    python tools/bank/build_advice.py data/source/bank/advice.jsonl      # from advice/*.txt
    python tools/bank/build_delivery.py data/source/bank/delivery.jsonl  # from delivery/*.txt

Change the text files, not the expanded ones. The other files in `data/source/bank/` are written by hand.
