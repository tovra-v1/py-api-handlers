from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/hash-01/Handler01151', methods=['GET'])
	def Handler01151_get():
		return Handler01151_post()

	@app.route('/api/hash-01/Handler01151', methods=['POST'])
	def Handler01151_post():
		RESPONSE = ""

		import helpers.separate_request
		scr = helpers.separate_request.request_wrapper(request)
		param = scr.get_safe_value("Handler01151")

		import configparser
		
		bar = 'safe!'
		conf72700 = configparser.ConfigParser()
		conf72700.add_section('section72700')
		conf72700.set('section72700', 'keyA-72700', 'a-Value')
		conf72700.set('section72700', 'keyB-72700', param)
		bar = conf72700.get('section72700', 'keyB-72700')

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

