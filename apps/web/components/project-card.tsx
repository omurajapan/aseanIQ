interface Props {
  projectName: string
  country: string
  budget: number
}

export default function ProjectCard(props: Props) {
  return (
    <div className="border rounded-xl p-4">
      <h2>{props.projectName}</h2>
      <p>{props.country}</p>
      <p>${props.budget}</p>
    </div>
  )
}
