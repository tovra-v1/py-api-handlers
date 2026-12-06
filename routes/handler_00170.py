from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-00/Handler00170', methods=['GET'])
	def Handler00170_get():
		return Handler00170_post()

	@app.route('/api/pathtraver-00/Handler00170', methods=['POST'])
	def Handler00170_post():
		RESPONSE = ""

		values = request.form.getlist("Handler00170")
		param = ""
		if values:
			param = values[0]

		import configparser
		
		bar = 'safe!'
		conf64047 = configparser.ConfigParser()
		conf64047.add_section('section64047')
		conf64047.set('section64047', 'keyA-64047', 'a_Value')
		conf64047.set('section64047', 'keyB-64047', param)
		bar = conf64047.get('section64047', 'keyA-64047')

		import codecs
		import helpers.utils

		try:
			fileTarget = codecs.open(f'{helpers.utils.TESTFILES_DIR}/{bar}','r','utf-8')

			RESPONSE += (
				f"Access to file: \'{escape_for_html(fileTarget.name)}\' created."
			)

			RESPONSE += (
				" And file already exists."
			)

		except FileNotFoundError:
			RESPONSE += (
				" But file doesn't exist yet."
			)

		return RESPONSE

