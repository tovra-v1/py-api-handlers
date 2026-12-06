from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/redirect-00/Handler01157', methods=['GET'])
	def Handler01157_get():
		return Handler01157_post()

	@app.route('/api/redirect-00/Handler01157', methods=['POST'])
	def Handler01157_post():
		RESPONSE = ""

		import helpers.separate_request
		scr = helpers.separate_request.request_wrapper(request)
		param = scr.get_safe_value("Handler01157")

		import helpers.ThingFactory
		
		thing = helpers.ThingFactory.createThing()
		bar = thing.doSomething(param)

		import flask

		return flask.redirect(bar)

		return RESPONSE

