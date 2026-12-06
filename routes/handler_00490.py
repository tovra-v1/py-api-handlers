from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/hash-00/Handler00490', methods=['GET'])
	def Handler00490_get():
		return Handler00490_post()

	@app.route('/api/hash-00/Handler00490', methods=['POST'])
	def Handler00490_post():
		RESPONSE = ""

		param = request.headers.get("Handler00490")
		if not param:
		    param = ""

		import configparser
		
		bar = 'safe!'
		conf24944 = configparser.ConfigParser()
		conf24944.add_section('section24944')
		conf24944.set('section24944', 'keyA-24944', 'a_Value')
		conf24944.set('section24944', 'keyB-24944', param)
		bar = conf24944.get('section24944', 'keyA-24944')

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

