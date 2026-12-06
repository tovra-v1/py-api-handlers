from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler01017', methods=['GET'])
	def Handler01017_get():
		return Handler01017_post()

	@app.route('/api/xss-00/Handler01017', methods=['POST'])
	def Handler01017_post():
		RESPONSE = ""

		parts = request.path.split("/")
		param = parts[1]
		if not param:
			param = ""

		map25383 = {}
		map25383['keyA-25383'] = 'a-Value'
		map25383['keyB-25383'] = param
		map25383['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map25383['keyB-25383']
		bar = map25383['keyA-25383']


		otherarg = "static text"
		RESPONSE += (
			'bar is \'{0}\' and otherarg is \'{1}\''.format(bar, otherarg)
		)

		return RESPONSE

