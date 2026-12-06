from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/hash-00/Handler00326', methods=['GET'])
	def Handler00326_get():
		return Handler00326_post()

	@app.route('/api/hash-00/Handler00326', methods=['POST'])
	def Handler00326_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_form_parameter("Handler00326")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf85125 = configparser.ConfigParser()
		conf85125.add_section('section85125')
		conf85125.set('section85125', 'keyA-85125', 'a-Value')
		conf85125.set('section85125', 'keyB-85125', param)
		bar = conf85125.get('section85125', 'keyB-85125')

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

