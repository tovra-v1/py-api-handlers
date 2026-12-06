from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler01014', methods=['GET'])
	def Handler01014_get():
		return Handler01014_post()

	@app.route('/api/xss-00/Handler01014', methods=['POST'])
	def Handler01014_post():
		RESPONSE = ""

		parts = request.path.split("/")
		param = parts[1]
		if not param:
			param = ""

		string47305 = 'help'
		string47305 += param
		string47305 += 'snapes on a plane'
		bar = string47305[4:-17]


		otherarg = "static text"
		RESPONSE += (
			f'bar is \'{bar}\' and otherarg is \'{otherarg}\''
		)

		return RESPONSE

