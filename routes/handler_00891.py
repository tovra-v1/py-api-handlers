from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/codeinj-00/Handler00891', methods=['GET'])
	def Handler00891_get():
		return Handler00891_post()

	@app.route('/api/codeinj-00/Handler00891', methods=['POST'])
	def Handler00891_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_query_parameter("Handler00891")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf8968 = configparser.ConfigParser()
		conf8968.add_section('section8968')
		conf8968.set('section8968', 'keyA-8968', 'a-Value')
		conf8968.set('section8968', 'keyB-8968', param)
		bar = conf8968.get('section8968', 'keyB-8968')

		try:
			RESPONSE += (
				eval(bar)
			)
		except:
			RESPONSE += (
				f'Error evaluating expression \'{escape_for_html(bar)}\''
			)

		return RESPONSE

