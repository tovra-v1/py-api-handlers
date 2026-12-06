from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/hash-00/Handler00248', methods=['GET'])
	def Handler00248_get():
		return Handler00248_post()

	@app.route('/api/hash-00/Handler00248', methods=['POST'])
	def Handler00248_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00248")
		param = ""
		if values:
			param = values[0]

		import configparser
		
		bar = 'safe!'
		conf78480 = configparser.ConfigParser()
		conf78480.add_section('section78480')
		conf78480.set('section78480', 'keyA-78480', 'a_Value')
		conf78480.set('section78480', 'keyB-78480', param)
		bar = conf78480.get('section78480', 'keyA-78480')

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

