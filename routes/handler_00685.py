from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-01/Handler00685', methods=['GET'])
	def Handler00685_get():
		return Handler00685_post()

	@app.route('/api/xpathi-01/Handler00685', methods=['POST'])
	def Handler00685_post():
		RESPONSE = ""

		param = request.args.get("Handler00685")
		if not param:
			param = ""

		map57334 = {}
		map57334['keyA-57334'] = 'a-Value'
		map57334['keyB-57334'] = param
		map57334['keyC'] = 'another-Value'
		bar = map57334['keyB-57334']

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

