from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/pathtraver-00/Handler00276', methods=['GET'])
	def Handler00276_get():
		return Handler00276_post()

	@app.route('/api/pathtraver-00/Handler00276', methods=['POST'])
	def Handler00276_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_form_parameter("Handler00276")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf17635 = configparser.ConfigParser()
		conf17635.add_section('section17635')
		conf17635.set('section17635', 'keyA-17635', 'a_Value')
		conf17635.set('section17635', 'keyB-17635', param)
		bar = conf17635.get('section17635', 'keyA-17635')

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

