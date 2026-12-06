from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-00/Handler00087', methods=['GET'])
	def Handler00087_get():
		return Handler00087_post()

	@app.route('/api/pathtraver-00/Handler00087', methods=['POST'])
	def Handler00087_post():
		RESPONSE = ""

		param = request.form.get("Handler00087")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf48394 = configparser.ConfigParser()
		conf48394.add_section('section48394')
		conf48394.set('section48394', 'keyA-48394', 'a-Value')
		conf48394.set('section48394', 'keyB-48394', param)
		bar = conf48394.get('section48394', 'keyB-48394')

		import os
		import helpers.utils

		fileName = f'{helpers.utils.TESTFILES_DIR}/{bar}'
		if os.path.exists(fileName):
			RESPONSE += ( f"File \'{escape_for_html(fileName)}\' exists." )
		else:
			RESPONSE += ( f"File \'{escape_for_html(fileName)}\' does not exist." )

		return RESPONSE

