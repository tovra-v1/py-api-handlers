from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/codeinj-00/Handler00161', methods=['GET'])
	def Handler00161_get():
		return Handler00161_post()

	@app.route('/api/codeinj-00/Handler00161', methods=['POST'])
	def Handler00161_post():
		RESPONSE = ""

		param = request.form.get("Handler00161")
		if not param:
			param = ""

		num = 106
		
		bar = "This should never happen" if (7*42) - num > 200 else param

		try:
			exec(bar)
		except:
			RESPONSE += (
				f'Error executing statement \'{escape_for_html(bar)}\''
			)

		return RESPONSE

