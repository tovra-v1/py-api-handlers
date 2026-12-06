from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00839', methods=['GET'])
	def Handler00839_get():
		return Handler00839_post()

	@app.route('/api/xss-00/Handler00839', methods=['POST'])
	def Handler00839_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_query_parameter("Handler00839")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf3721 = configparser.ConfigParser()
		conf3721.add_section('section3721')
		conf3721.set('section3721', 'keyA-3721', 'a-Value')
		conf3721.set('section3721', 'keyB-3721', param)
		bar = conf3721.get('section3721', 'keyB-3721')


		otherarg = "static text"
		RESPONSE += (
			f'bar is \'{bar}\' and otherarg is \'{otherarg}\''
		)

		return RESPONSE

