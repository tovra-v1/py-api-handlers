from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-01/Handler00551', methods=['GET'])
	def Handler00551_get():
		return Handler00551_post()

	@app.route('/api/xpathi-01/Handler00551', methods=['POST'])
	def Handler00551_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00551")
		
		if headers:
			param = headers[0]

		map41756 = {}
		map41756['keyA-41756'] = 'a-Value'
		map41756['keyB-41756'] = param
		map41756['keyC'] = 'another-Value'
		bar = "safe!"
		bar = map41756['keyB-41756']
		bar = map41756['keyA-41756']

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

