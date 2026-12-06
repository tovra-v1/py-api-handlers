from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/codeinj-00/Handler00346', methods=['GET'])
	def Handler00346_get():
		return Handler00346_post()

	@app.route('/api/codeinj-00/Handler00346', methods=['POST'])
	def Handler00346_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_form_parameter("Handler00346")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf43631 = configparser.ConfigParser()
		conf43631.add_section('section43631')
		conf43631.set('section43631', 'keyA-43631', 'a_Value')
		conf43631.set('section43631', 'keyB-43631', param)
		bar = conf43631.get('section43631', 'keyA-43631')

		try:
			exec(bar)
		except:
			RESPONSE += (
				f'Error executing statement \'{escape_for_html(bar)}\''
			)

		return RESPONSE

