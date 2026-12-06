from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/hash-01/Handler00707', methods=['GET'])
	def Handler00707_get():
		return Handler00707_post()

	@app.route('/api/hash-01/Handler00707', methods=['POST'])
	def Handler00707_post():
		RESPONSE = ""

		param = request.args.get("Handler00707")
		if not param:
			param = ""

		map47971 = {}
		map47971['keyA-47971'] = 'a-Value'
		map47971['keyB-47971'] = param
		map47971['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map47971['keyB-47971']
		bar = map47971['keyA-47971']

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

		hash = hashlib.new('md5')
		hash.update(input)

		result = hash.digest()
		f = open(f'{helpers.utils.TESTFILES_DIR}/passwordFile.txt', 'a')
		f.write(f'hash_value={base64.b64encode(result)}\n')
		RESPONSE += (
			f'Sensitive value \'{helpers.utils.escape_for_html(input.decode('utf-8'))}\' hashed and stored.'
		)
		f.close()

		return RESPONSE

