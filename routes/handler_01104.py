from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-01/Handler01104', methods=['GET'])
	def Handler01104_get():
		return Handler01104_post()

	@app.route('/api/xss-01/Handler01104', methods=['POST'])
	def Handler01104_post():
		RESPONSE = ""

		import helpers.separate_request
		scr = helpers.separate_request.request_wrapper(request)
		param = scr.get_safe_value("Handler01104")

		import helpers.ThingFactory
		
		thing = helpers.ThingFactory.createThing()
		bar = thing.doSomething(param)


		RESPONSE += (
			f'Parameter value: {bar}'
		)

		return RESPONSE

