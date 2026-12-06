from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-01/Handler00918', methods=['GET'])
	def Handler00918_get():
		return Handler00918_post()

	@app.route('/api/pathtraver-01/Handler00918', methods=['POST'])
	def Handler00918_post():
		RESPONSE = ""

		import urllib.parse
		
		query_string = request.query_string.decode('utf-8')
		paramLoc = query_string.find("Handler00918" + '=')
		if paramLoc == -1:
			return f"request.query_string did not contain expected parameter \'{"Handler00918"}\'."
		param = query_string[paramLoc + len("Handler00918") + 1:]
		ampLoc = param.find('&')
		if ampLoc != -1:
			param = param[:ampLoc]
		
		param = urllib.parse.unquote_plus(param)

		import configparser
		
		bar = 'safe!'
		conf26719 = configparser.ConfigParser()
		conf26719.add_section('section26719')
		conf26719.set('section26719', 'keyA-26719', 'a-Value')
		conf26719.set('section26719', 'keyB-26719', param)
		bar = conf26719.get('section26719', 'keyB-26719')

		import pathlib
		import helpers.utils

		static_files = pathlib.Path(helpers.utils.TESTFILES_DIR)
		p = static_files / bar
		if p.exists():
			RESPONSE += ( f"File \'{escape_for_html(str(p))}\' exists." )
		else:
			RESPONSE += ( f"File \'{escape_for_html(str(p))}\' does not exist." )

		return RESPONSE

