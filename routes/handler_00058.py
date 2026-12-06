from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/hash-00/Handler00058', methods=['GET'])
	def Handler00058_get():
		response = make_response(render_template('web/hash-00/Handler00058.html'))
		response.set_cookie('Handler00058', 'someSecret',
			max_age=60*3,
			secure=True,
			path=request.path,
			domain='localhost')
		return response
		return Handler00058_post()

	@app.route('/api/hash-00/Handler00058', methods=['POST'])
	def Handler00058_post():
		RESPONSE = ""

		import urllib.parse
		param = urllib.parse.unquote_plus(request.cookies.get("Handler00058", "noCookieValueSupplied"))

		import configparser
		
		bar = 'safe!'
		conf69840 = configparser.ConfigParser()
		conf69840.add_section('section69840')
		conf69840.set('section69840', 'keyA-69840', 'a_Value')
		conf69840.set('section69840', 'keyB-69840', param)
		bar = conf69840.get('section69840', 'keyA-69840')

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

