from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00840', methods=['GET'])
	def Handler00840_get():
		return Handler00840_post()

	@app.route('/api/xss-00/Handler00840', methods=['POST'])
	def Handler00840_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_query_parameter("Handler00840")
		if not param:
			param = ""

		map52374 = {}
		map52374['keyA-52374'] = 'a-Value'
		map52374['keyB-52374'] = param
		map52374['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map52374['keyB-52374']
		bar = map52374['keyA-52374']


		otherarg = "static text"
		RESPONSE += (
			'bar is \'{0}\' and otherarg is \'{1}\''.format(bar, otherarg)
		)

		return RESPONSE

