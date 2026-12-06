from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-01/Handler01010', methods=['GET'])
	def Handler01010_get():
		return Handler01010_post()

	@app.route('/api/pathtraver-01/Handler01010', methods=['POST'])
	def Handler01010_post():
		RESPONSE = ""

		parts = request.path.split("/")
		param = parts[1]
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf4176 = configparser.ConfigParser()
		conf4176.add_section('section4176')
		conf4176.set('section4176', 'keyA-4176', 'a_Value')
		conf4176.set('section4176', 'keyB-4176', param)
		bar = conf4176.get('section4176', 'keyA-4176')

		import pathlib
		import helpers.utils

		static_files = pathlib.Path(helpers.utils.TESTFILES_DIR)
		p = (static_files / bar).resolve()

		if not str(p).startswith(str(static_files)):
			RESPONSE += (
				"Invalid Path."
			)
			return RESPONSE
		
		if p.exists():
			RESPONSE += ( f"File \'{escape_for_html(str(p))}\' exists." )
		else:
			RESPONSE += ( f"File \'{escape_for_html(str(p))}\' does not exist." )

		return RESPONSE

