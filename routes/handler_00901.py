from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/deserialization-00/Handler00901', methods=['GET'])
	def Handler00901_get():
		return Handler00901_post()

	@app.route('/api/deserialization-00/Handler00901', methods=['POST'])
	def Handler00901_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_query_parameter("Handler00901")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf39670 = configparser.ConfigParser()
		conf39670.add_section('section39670')
		conf39670.set('section39670', 'keyA-39670', 'a_Value')
		conf39670.set('section39670', 'keyB-39670', param)
		bar = conf39670.get('section39670', 'keyA-39670')

		import yaml

		try:
			yobj = yaml.safe_load(bar)

			RESPONSE += (
				yobj['text']
			)
		except:
			RESPONSE += (
				"There was an error loading the configuration"
			)

		return RESPONSE

