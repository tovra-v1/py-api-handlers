from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-01/Handler00835', methods=['GET'])
	def Handler00835_get():
		return Handler00835_post()

	@app.route('/api/pathtraver-01/Handler00835', methods=['POST'])
	def Handler00835_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_query_parameter("Handler00835")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf39726 = configparser.ConfigParser()
		conf39726.add_section('section39726')
		conf39726.set('section39726', 'keyA-39726', 'a-Value')
		conf39726.set('section39726', 'keyB-39726', param)
		bar = conf39726.get('section39726', 'keyB-39726')

		import pathlib
		import helpers.utils

		static_files = pathlib.Path(helpers.utils.TESTFILES_DIR)
		p = static_files / bar
		if p.exists():
			RESPONSE += ( f"File \'{escape_for_html(str(p))}\' exists." )
		else:
			RESPONSE += ( f"File \'{escape_for_html(str(p))}\' does not exist." )

		return RESPONSE

