from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/hash-00/Handler00142', methods=['GET'])
	def Handler00142_get():
		return Handler00142_post()

	@app.route('/api/hash-00/Handler00142', methods=['POST'])
	def Handler00142_post():
		RESPONSE = ""

		param = request.form.get("Handler00142")
		if not param:
			param = ""

		map71621 = {}
		map71621['keyA-71621'] = 'a-Value'
		map71621['keyB-71621'] = param
		map71621['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map71621['keyB-71621']
		bar = map71621['keyA-71621']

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

