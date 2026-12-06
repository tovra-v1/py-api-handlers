from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xss-00/Handler00362', methods=['GET'])
	def Handler00362_get():
		return Handler00362_post()

	@app.route('/api/xss-00/Handler00362', methods=['POST'])
	def Handler00362_post():
		RESPONSE = ""

		param = ""
		for name in request.form.keys():
			if "Handler00362" in request.form.getlist(name):
				param = name
				break

		import helpers.ThingFactory
		
		thing = helpers.ThingFactory.createThing()
		bar = thing.doSomething(param)


		otherarg = "static text"
		RESPONSE += (
			f'bar is \'{bar}\' and otherarg is \'{otherarg}\''
		)

		return RESPONSE

