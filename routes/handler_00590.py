from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/hash-00/Handler00590', methods=['GET'])
	def Handler00590_get():
		return Handler00590_post()

	@app.route('/api/hash-00/Handler00590', methods=['POST'])
	def Handler00590_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00590")
		
		if headers:
			param = headers[0]

		superstring = f'85324{param}abcd'
		bar = superstring[len('85324'):len(superstring)-5]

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

		hash = hashlib.sha512()
		hash.update(input)

		result = hash.digest()
		f = open(f'{helpers.utils.TESTFILES_DIR}/passwordFile.txt', 'a')
		f.write(f'hash_value={base64.b64encode(result)}\n')
		RESPONSE += (
			f'Sensitive value \'{helpers.utils.escape_for_html(input.decode('utf-8'))}\' hashed and stored.'
		)
		f.close()

		return RESPONSE

