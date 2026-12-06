from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/codeinj-00/Handler00729', methods=['GET'])
	def Handler00729_get():
		return Handler00729_post()

	@app.route('/api/codeinj-00/Handler00729', methods=['POST'])
	def Handler00729_post():
		RESPONSE = ""

		param = request.args.get("Handler00729")
		if not param:
			param = ""

		string88367 = 'help'
		string88367 += param
		string88367 += 'snapes on a plane'
		bar = string88367[4:-17]

		try:
			exec(bar)
		except:
			RESPONSE += (
				f'Error executing statement \'{escape_for_html(bar)}\''
			)

		return RESPONSE

