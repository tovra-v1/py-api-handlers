from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/hash-01/Handler00802', methods=['GET'])
	def Handler00802_get():
		return Handler00802_post()

	@app.route('/api/hash-01/Handler00802', methods=['POST'])
	def Handler00802_post():
		RESPONSE = ""

		values = request.args.getlist("Handler00802")
		param = ""
		if values:
			param = values[0]

		string16568 = 'help'
		string16568 += param
		string16568 += 'snapes on a plane'
		bar = string16568[4:-17]

		import hashlib, base64
		import io, helpers.utils

		input = ''
		if isinstance(bar, str):
			input = bar.encode('utf-8')
		elif isinstance(bar, io.IOBase):
			input = bar.read(1000)

		if len(input) == 0:
			RESPONSE += (
				'Cannot generate hash: Input was empty.'
			)
			return RESPONSE

		hash = hashlib.new('sha384')
		hash.update(input)

		result = hash.digest()
		f = open(f'{helpers.utils.TESTFILES_DIR}/passwordFile.txt', 'a')
		f.write(f'hash_value={base64.b64encode(result)}\n')
		RESPONSE += (
			f'Sensitive value \'{helpers.utils.escape_for_html(input.decode('utf-8'))}\' hashed and stored.'
		)
		f.close()

		return RESPONSE

