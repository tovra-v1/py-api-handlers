from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/trustbound-00/Handler00338', methods=['GET'])
	def Handler00338_get():
		return Handler00338_post()

	@app.route('/api/trustbound-00/Handler00338', methods=['POST'])
	def Handler00338_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_form_parameter("Handler00338")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf51455 = configparser.ConfigParser()
		conf51455.add_section('section51455')
		conf51455.set('section51455', 'keyA-51455', 'a-Value')
		conf51455.set('section51455', 'keyB-51455', param)
		bar = conf51455.get('section51455', 'keyB-51455')

		import flask

		flask.session['userid'] = bar

		RESPONSE += (
			f'Item: \'userid\' with value \'{escape_for_html(bar)}'
			'\'saved in session.'
		)

		return RESPONSE

