from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/hash-00/Handler00245', methods=['GET'])
	def Handler00245_get():
		return Handler00245_post()

	@app.route('/api/hash-00/Handler00245', methods=['POST'])
	def Handler00245_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00245")
		param = ""
		if values:
			param = values[0]

		import configparser
		
		bar = 'safe!'
		conf2489 = configparser.ConfigParser()
		conf2489.add_section('section2489')
		conf2489.set('section2489', 'keyA-2489', 'a_Value')
		conf2489.set('section2489', 'keyB-2489', param)
		bar = conf2489.get('section2489', 'keyA-2489')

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

		hash = hashlib.new('sha384')
		hash.update(input)

		result = hash.digest()
		f = open(f'{helpers.utils.TESTFILES_DIR}/passwordFile.txt', 'a')
		f.write(f'hash_value={base64.b64encode(result)}\n')
		RESPONSE += (
			f'Sensitive value \'{helpers.utils.escape_for_html(input.decode('utf-8'))}\' hashed and stored.'
		)
		f.close()

		return RESPONSE

