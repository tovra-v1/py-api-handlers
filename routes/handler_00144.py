from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/hash-00/Handler00144', methods=['GET'])
	def Handler00144_get():
		return Handler00144_post()

	@app.route('/api/hash-00/Handler00144', methods=['POST'])
	def Handler00144_post():
		RESPONSE = ""

		param = request.form.get("Handler00144")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf18029 = configparser.ConfigParser()
		conf18029.add_section('section18029')
		conf18029.set('section18029', 'keyA-18029', 'a-Value')
		conf18029.set('section18029', 'keyB-18029', param)
		bar = conf18029.get('section18029', 'keyB-18029')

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

		hash = hashlib.sha384()
		hash.update(input)

		result = hash.digest()
		f = open(f'{helpers.utils.TESTFILES_DIR}/passwordFile.txt', 'a')
		f.write(f'hash_value={base64.b64encode(result)}\n')
		RESPONSE += (
			f'Sensitive value \'{helpers.utils.escape_for_html(input.decode('utf-8'))}\' hashed and stored.'
		)
		f.close()

		return RESPONSE

