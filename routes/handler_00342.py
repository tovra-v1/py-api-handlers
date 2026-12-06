from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/codeinj-00/Handler00342', methods=['GET'])
	def Handler00342_get():
		return Handler00342_post()

	@app.route('/api/codeinj-00/Handler00342', methods=['POST'])
	def Handler00342_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_form_parameter("Handler00342")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf31504 = configparser.ConfigParser()
		conf31504.add_section('section31504')
		conf31504.set('section31504', 'keyA-31504', 'a-Value')
		conf31504.set('section31504', 'keyB-31504', param)
		bar = conf31504.get('section31504', 'keyB-31504')

		try:
			RESPONSE += (
				eval(bar)
			)
		except:
			RESPONSE += (
				f'Error evaluating expression \'{escape_for_html(bar)}\''
			)

		return RESPONSE

