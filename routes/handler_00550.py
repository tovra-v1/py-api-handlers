from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-01/Handler00550', methods=['GET'])
	def Handler00550_get():
		return Handler00550_post()

	@app.route('/api/xpathi-01/Handler00550', methods=['POST'])
	def Handler00550_post():
		RESPONSE = ""

		param = ""
		headers = request.headers.getlist("Handler00550")
		
		if headers:
			param = headers[0]

		map16095 = {}
		map16095['keyA-16095'] = 'a-Value'
		map16095['keyB-16095'] = param
		map16095['keyC'] = 'another-Value'
		bar = map16095['keyB-16095']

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

