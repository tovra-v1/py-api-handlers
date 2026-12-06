from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-01/Handler01115', methods=['GET'])
	def Handler01115_get():
		return Handler01115_post()

	@app.route('/api/xss-01/Handler01115', methods=['POST'])
	def Handler01115_post():
		RESPONSE = ""

		import helpers.separate_request
		scr = helpers.separate_request.request_wrapper(request)
		param = scr.get_safe_value("Handler01115")

		string70586 = 'help'
		string70586 += param
		string70586 += 'snapes on a plane'
		bar = string70586[4:-17]


		otherarg = "static text"
		RESPONSE += (
			'bar is \'%s\' and otherarg is \'%s\'' % (bar, otherarg)
		)

		return RESPONSE

