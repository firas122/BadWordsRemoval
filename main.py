import os
import re
import flask
from flask import request

app = flask.Flask(__name__)

# Each entry is a regex pattern matching an obfuscated/variant spelling of a
# blocked word. Kept as raw pattern strings so new words can be added without
# touching the matching logic below.
BLOCKED_WORD_PATTERNS = [
    r'[zZ]{1}[eE]+[bB]+[iI]*',
    r'[mM]*[nN]{1}[aA]+[yY]+[eE]*[kK]+[aA]*',
    r'[3]{0,1}[aA]+[sS]+[bB]+[aA]+',
    r'[mM]+[iI]+[bB]+[oO]+[uU]+[nN]+',
    r'[Ww]+[aA]+[bB]+[nN]+[aA]+',
    r'[mM]+[aA]+[kK]+[7]+[oO]+[uU]+[tT]{1}',
    r'[kK]+[aA]+[7]+[tT]+[aA]+',
    r'[kK]+[aA]+[bB]+[oO]+[uU]+[lL]+',
    r'[zZ]+[aA]+[bB]+[oO]+[uU]+[rR]+[aA]*',
    r'[zZ]+[bB]+[aA]+[rR]+',
    r'[nN]+[aA]+[mM]+|[9]+[aA]+[7hH]+[bB]+[aA]+|[9]+[aA]+[7hH]+[bB]+[oO]+[uU]+[nN]+',
]

VALID_OPS = {"rp", "rm"}


def apply_op(word, op):
    if op == "rp":
        return "*" * len(word)
    if op == "rm":
        return ""
    return word


@app.route('/do', methods=['GET', 'POST'])
def home():
    if request.method != 'POST':
        return {"error": "use POST with form fields 'string' and 'op'"}, 405

    text = request.form.get('string')
    op = request.form.get('op')

    if not text:
        return {"error": "missing required form field 'string'"}, 400
    if op not in VALID_OPS:
        return {"error": "invalid param op"}, 400

    words = text.split(" ")
    for i, word in enumerate(words):
        if any(re.search(pattern, word) for pattern in BLOCKED_WORD_PATTERNS):
            words[i] = apply_op(word, op)

    return {"res": " ".join(words)}


port = int(os.environ.get("PORT", 5000))
if __name__ == "__main__":
    debug = os.environ.get("FLASK_DEBUG", "false").lower() == "true"
    app.run(host='0.0.0.0', port=port, debug=debug)
