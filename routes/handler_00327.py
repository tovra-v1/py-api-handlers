from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/hash-00/Handler00327', methods=['GET'])
	def Handler00327_get():
		return Handler00327_post()

	@app.route('/api/hash-00/Handler00327', methods=['POST'])
	def Handler00327_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_form_parameter("Handler00327")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf75704 = configparser.ConfigParser()
		conf75704.add_section('section75704')
		conf75704.set('section75704', 'keyA-75704', 'a_Value')
		conf75704.set('section75704', 'keyB-75704', param)
		bar = conf75704.get('section75704', 'keyA-75704')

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

		hash = hashlib.md5()
		hash.update(input)

		result = hash.digest()
		f = open(f'{helpers.utils.TESTFILES_DIR}/passwordFile.txt', 'a')
		f.write(f'hash_value={base64.b64encode(result)}\n')
		RESPONSE += (
			f'Sensitive value \'{helpers.utils.escape_for_html(input.decode('utf-8'))}\' hashed and stored.'
		)
		f.close()

		return RESPONSE

