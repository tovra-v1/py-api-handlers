from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-01/Handler01155', methods=['GET'])
	def Handler01155_get():
		return Handler01155_post()

	@app.route('/api/xss-01/Handler01155', methods=['POST'])
	def Handler01155_post():
		RESPONSE = ""

		import helpers.separate_request
		scr = helpers.separate_request.request_wrapper(request)
		param = scr.get_safe_value("Handler01155")

		import configparser
		
		bar = 'safe!'
		conf95902 = configparser.ConfigParser()
		conf95902.add_section('section95902')
		conf95902.set('section95902', 'keyA-95902', 'a_Value')
		conf95902.set('section95902', 'keyB-95902', param)
		bar = conf95902.get('section95902', 'keyA-95902')


		RESPONSE += (
			'The value of the bar parameter is now in a custom header.'
		)

		RESPONSE = make_response((RESPONSE, {'yourHandler01155': bar}))
		

		return RESPONSE

