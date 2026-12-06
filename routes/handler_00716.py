from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/hash-01/Handler00716', methods=['GET'])
	def Handler00716_get():
		return Handler00716_post()

	@app.route('/api/hash-01/Handler00716', methods=['POST'])
	def Handler00716_post():
		RESPONSE = ""

		param = request.args.get("Handler00716")
		if not param:
			param = ""

		string31356 = ''
		data12 = ''
		copy = string31356
		string31356 = ''
		string31356 += param
		copy += 'SomeOKString'
		bar = copy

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

		hash = hashlib.sha1()
		hash.update(input)

		result = hash.digest()
		f = open(f'{helpers.utils.TESTFILES_DIR}/passwordFile.txt', 'a')
		f.write(f'hash_value={base64.b64encode(result)}\n')
		RESPONSE += (
			f'Sensitive value \'{helpers.utils.escape_for_html(input.decode('utf-8'))}\' hashed and stored.'
		)
		f.close()

		return RESPONSE

