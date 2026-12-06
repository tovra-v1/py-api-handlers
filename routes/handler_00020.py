from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-00/Handler00020', methods=['GET'])
	def Handler00020_get():
		response = make_response(render_template('web/xpathi-00/Handler00020.html'))
		response.set_cookie('Handler00020', '2222',
			max_age=60*3,
			secure=True,
			path=request.path,
			domain='localhost')
		return response
		return Handler00020_post()

	@app.route('/api/xpathi-00/Handler00020', methods=['POST'])
	def Handler00020_post():
		RESPONSE = ""

		import urllib.parse
		param = urllib.parse.unquote_plus(request.cookies.get("Handler00020", "noCookieValueSupplied"))

		map93677 = {}
		map93677['keyA-93677'] = 'a-Value'
		map93677['keyB-93677'] = param
		map93677['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map93677['keyB-93677']
		bar = map93677['keyA-93677']

		import lxml.etree
		import helpers.utils

		try:
			if '\'' in bar:
				RESPONSE += (
					"Employee ID must not contain apostrophes"
				)
				return RESPONSE

			fd = open(f'{helpers.utils.RES_DIR}/employees.xml', 'rb')
			root = lxml.etree.parse(fd)
			query = f'/Employees/Employee[@emplid=\'{bar}\']'
			nodes = root.xpath(query)
			node_strings = []
			for node in nodes:
				node_strings.append(' '.join([e.text for e in node]))

			RESPONSE += (
				f'Your XPATH query results are: <br>[ {', '.join(node_strings)} ]'
			)
		except:
			RESPONSE += (
				f'Error parsing XPath Query: \'{escape_for_html(query)}\''
			)

		return RESPONSE

