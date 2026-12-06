from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/hash-00/Handler00487', methods=['GET'])
	def Handler00487_get():
		return Handler00487_post()

	@app.route('/api/hash-00/Handler00487', methods=['POST'])
	def Handler00487_post():
		RESPONSE = ""

		param = request.headers.get("Handler00487")
		if not param:
		    param = ""

		import configparser
		
		bar = 'safe!'
		conf12821 = configparser.ConfigParser()
		conf12821.add_section('section12821')
		conf12821.set('section12821', 'keyA-12821', 'a-Value')
		conf12821.set('section12821', 'keyB-12821', param)
		bar = conf12821.get('section12821', 'keyB-12821')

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

		hash = hashlib.new('sha512')
		hash.update(input)

		result = hash.digest()
		f = open(f'{helpers.utils.TESTFILES_DIR}/passwordFile.txt', 'a')
		f.write(f'hash_value={base64.b64encode(result)}\n')
		RESPONSE += (
			f'Sensitive value \'{helpers.utils.escape_for_html(input.decode('utf-8'))}\' hashed and stored.'
		)
		f.close()

		return RESPONSE

